"""Bounded public-page evidence capture; never grants market/build approval."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import http.client
import ipaddress
import json
import re
from pathlib import Path
import socket
import ssl
from urllib.parse import urlsplit
import uuid

MAX_BYTES = 1_000_000
CATEGORIES = {'demand', 'competition', 'price', 'cost', 'selling_route'}


class PageText(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []; self.hidden = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript'): self.hidden += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript'): self.hidden = max(0, self.hidden - 1)
    def handle_data(self, data):
        if not self.hidden and data.strip(): self.parts.append(data.strip())


def public_target(url):
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password
            or parsed.port not in (None, 443) or parsed.fragment or len(url) > 2048
            or any(ord(c) < 33 for c in url)):
        raise ValueError('Only public HTTPS URLs without credentials/fragments are accepted')
    addresses = sorted({x[4][0] for x in socket.getaddrinfo(parsed.hostname, 443, type=socket.SOCK_STREAM)})
    if not addresses or any(not ipaddress.ip_address(a).is_global for a in addresses):
        raise ValueError('Private, local and reserved addresses are blocked')
    return parsed, addresses[0]


def fetch_page(url):
    parsed, address = public_target(url)
    # Pin validated DNS result; TLS still authenticates the original hostname.
    connection = http.client.HTTPSConnection(parsed.hostname, timeout=12, context=ssl.create_default_context())
    try:
        with socket.create_connection((address, 443), timeout=12) as transport:
            connection.sock = ssl.create_default_context().wrap_socket(transport, server_hostname=parsed.hostname)
        connection.request('GET', parsed.path + ('?' + parsed.query if parsed.query else '') or '/',
                           headers={'User-Agent': 'HermesResearch/1.0', 'Accept-Encoding': 'identity'})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f'HTTP {response.status}; redirects, login and retry are not automatic')
        mime = response.getheader('Content-Type', '').split(';')[0].lower().strip()
        if mime not in ('text/html', 'text/plain', 'application/json'):
            raise ValueError('Unsupported content type')
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES: raise ValueError('Source exceeds capture limit')
        text = raw.decode('utf-8', errors='replace')
        if mime == 'text/html':
            parser = PageText(); parser.feed(text); text = '\n'.join(parser.parts)
        if len(text.strip()) < 40: raise ValueError('Readable content missing')
        return {'url': url, 'retrieved_at': datetime.now(timezone.utc).isoformat(),
                'status': 'PAGE_CAPTURED_NOT_CLAIM_VERIFIED', 'http_status': 200,
                'publication_date': 'UNKNOWN', 'independent_claim_review': 'NOT_RUN',
                'body_sha256': hashlib.sha256(raw).hexdigest(),
                'text_sha256': hashlib.sha256(text.encode()).hexdigest(), 'text': text}
    finally:
        connection.close()


def research(brief, output_root, fetcher=fetch_page):
    if not isinstance(brief, dict) or not isinstance(brief.get('idea'), str) or not brief['idea'].strip():
        raise ValueError('A nonempty idea is required')
    if len(brief['idea']) > 500: raise ValueError('Idea exceeds 500 characters')
    sources = brief.get('sources')
    if not isinstance(sources, list) or not 1 <= len(sources) <= 10:
        raise ValueError('Provide 1–10 discovered source URLs')
    for item in sources:
        if not isinstance(item, dict) or item.get('category') not in CATEGORIES or not isinstance(item.get('url'), str):
            raise ValueError('Each source needs a valid category and URL')
    run = Path(output_root) / str(uuid.uuid4()); run.mkdir(parents=True, mode=0o700)
    captures = []; observations = []; excerpts = []
    for index, item in enumerate(sources):
        try:
            capture = fetcher(item['url'])
            capture['category'] = item['category']
            capture['id'] = f'S{index+1}'
            (run / f'S{index+1}.json').write_text(json.dumps(capture, indent=2))
            # ponytail: bounded relevant-line selection; retrieval is not semantic verification.
            terms=set(re.findall(r'[a-z]{4,}',brief['idea'].lower()))
            lines=capture['text'].splitlines()
            ranked=sorted(range(len(lines)),key=lambda n:sum(w in lines[n].lower() for w in terms)+2*bool(re.search(r'[$€£]|\bprice|\bsales|\breviews|\bcustomer',lines[n].lower())),reverse=True)
            chosen=sorted(set(ranked[:24]))
            excerpt_text='\n'.join(lines[n] for n in chosen)[:6500]
            excerpts.append({'path':item['url'],'line':1,'text':excerpt_text or capture['text'][:3500]})
            excerpt = item.get('excerpt', '')
            matched = bool(isinstance(excerpt, str) and len(excerpt.strip()) >= 20 and excerpt in capture['text'])
            observations.append({'source_id': capture['id'], 'category': item['category'],
                'excerpt': excerpt if matched else None,
                'finding': item.get('finding', ''),
                'status': 'EXCERPT_MATCHED_INTERPRETATION_UNVERIFIED' if matched else 'NEEDS_SOURCE_REVIEW'})
            captures.append({k:v for k,v in capture.items() if k != 'text'})
        except (OSError, ValueError, http.client.HTTPException) as error:
            captures.append({'id': f'S{index+1}', 'url': item['url'], 'category': item['category'],
                             'status': 'INACCESSIBLE', 'reason': str(error)[:250]})
    covered = {o['category'] for o in observations if o['excerpt']}
    result = {'idea': brief['idea'], 'created_at': datetime.now(timezone.utc).isoformat(),
        'sources': captures, 'observations': observations, 'source_excerpts':excerpts,
        'discovery': brief.get('discovery', {'status':'OWNER_SUPPLIED_URLS'}),
        'missing_reviewed_categories': sorted(CATEGORIES - covered),
        'outcome': 'VALIDATE_MORE', 'build_handoff': None, 'external_actions_enabled': False,
        'blockers': ['Captured pages and exact quotes do not prove buyer demand, sales or profit.',
                     'Independent claim review and the canonical decision gates still required.',
                     'No product selection, build or launch authority is granted.']}
    (run / 'report.json').write_text(json.dumps(result, indent=2))
    lines = ['# Market research evidence', '', 'Idea: '+brief['idea'], '',
             'Result: more verification required. No build approval.', '',
             '## Sources', *[f"- {s['id']} ({s['category']}): {s['url']} — {s['status']}" for s in captures], '',
             '## Missing reviewed categories', ', '.join(result['missing_reviewed_categories']) or 'None; claim review still required.', '',
             '## Limits', *['- '+x for x in result['blockers']]]
    (run / 'report.md').write_text('\n'.join(lines)+'\n')
    return run, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('brief', type=Path)
    parser.add_argument('--output', type=Path, default=Path('research/validation/market_runs'))
    args = parser.parse_args()
    run, result = research(json.loads(args.brief.read_text()), args.output)
    print(json.dumps({'report': str(run/'report.md'), 'outcome': result['outcome']}))


if __name__ == '__main__': main()


def investigate(idea, output_root, discoverer, auditor, collector=research):
    """Two bounded search rounds. Missing buyer proof never becomes build authority."""
    root=Path(output_root); rounds=[]; seen=set(); combined=None; question=idea
    stop='ROUND_LIMIT_REACHED'
    for number in range(2):
        try:
            discovery=discoverer(question)
        except (ValueError,OSError):
            if combined is None:raise
            stop='FOLLOWUP_SEARCH_UNAVAILABLE';break
        fresh=[s for s in discovery['sources'] if s['url'] not in seen]
        if not fresh:
            if combined is None:raise ValueError('Search found no usable sources')
            stop='NO_NEW_SOURCES';break
        seen.update(s['url'] for s in fresh)
        directory,current=collector({'idea':idea,'sources':fresh,'discovery':discovery},root)
        if combined is None:combined=current
        else:
            offset=len(combined['sources'])
            for source in current['sources']:source['id']=f'S{offset+int(source["id"][1:])}'
            for observation in current.get('observations',[]):observation['source_id']=f'S{offset+int(observation["source_id"][1:])}'
            for key in ('sources','source_excerpts','observations'):combined[key].extend(current.get(key,[]))
        excerpts=combined.get('source_excerpts',[])
        review=auditor(idea,excerpts) if excerpts else {'status':'NO_READABLE_EVIDENCE','findings':[], 'missing_questions':['No captured evidence available.'],'candidate_options':[]}
        rounds.append({'round':number+1,'capture_directory':str(directory),'new_source_count':len(fresh),'review':review})
        if not excerpts:stop='NO_READABLE_EVIDENCE';break
        if review['status']!='MODEL_REVIEW_NOT_MARKET_VERIFICATION':stop='REVIEW_UNAVAILABLE';break
        gaps=review.get('missing_questions',[])
        if not gaps:stop='REVIEW_COMPLETE_NOT_BUILD_APPROVAL';break
        if number==0:
            question=(idea[:200]+' Follow-up research: '+ '; '.join(gaps))[:500]
    combined['investigation']={'rounds':rounds,'stop_reason':stop,'maximum_rounds':2,
        'market_claims_verified':False,'owner_action_required':True}
    final=root/('investigation-'+str(uuid.uuid4()));final.mkdir(mode=0o700,parents=True)
    (final/'report.json').write_text(json.dumps(combined,indent=2))
    return final,combined


def fallback_summary(result):
    rounds=result.get('investigation',{}).get('rounds',[])
    options=[];gaps=[]
    for step in rounds:
        review=step.get('review',{})
        for item in review.get('candidate_options',[]):
            if item not in options:options.append(item)
        if review.get('status')=='MODEL_REVIEW_NOT_MARKET_VERIFICATION':gaps=review.get('missing_questions',[])
    lines=['Aakhri AI explanation nahi ban saki. Research save hai; neeche model-review ke adhure suggestions hain, verified demand nahi.']
    if options:lines+=['Possible options:']+['- '+o for o in options[:3]]
    lines+=['Abhi kya jaanchna baaki hai:']+['- '+q for q in gaps[:4]]
    lines+=['Agla kadam: in missing facts ko validate karo. Product build ya sale approve nahi hui.']
    return '\n'.join(lines)
