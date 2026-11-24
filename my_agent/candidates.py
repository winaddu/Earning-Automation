"""Research candidates use the existing contract/evaluator without editing old ledger."""
import hashlib
import json
import re
from .operations import CONTRACT
from .runtime import ROOT
from tools.select_opportunity import assess_ledger


def intake_research(result,root=ROOT):
    contract=(root/CONTRACT).read_text()
    rules={m.group(1):m.group(2)+' — '+m.group(3) for m in re.finditer(r'^\| ([A-J]) — (.*?) \| (.*?) \|$',contract,re.M)}
    if set(rules)!=set('ABCDEFGHIJ'):raise ValueError('Decision contract gate definitions changed')
    names=[];findings=[]
    for step in result.get('investigation',{}).get('rounds',[]):
        review=step.get('review',{})
        if review.get('status')!='MODEL_REVIEW_NOT_MARKET_VERIFICATION':continue
        for name in review.get('candidate_options',[]):
            if isinstance(name,str) and name.strip() and name not in names:names.append(name[:300])
        findings+=review.get('findings',[])
    ledger={'format':'hermes.candidate-claim-ledger','version':'1.0.0','candidates':[],'sources':[],'claims':[],'gates':[]}
    source_ids={};pool=[]
    for source in result['sources']:
        sid='RS-'+hashlib.sha256(source['url'].encode()).hexdigest()[:14]
        if source['url'] in source_ids:continue
        source_ids[source['url']]=sid
        ledger['sources'].append({'source_id':sid,'url':source['url'],'source_type':'CAPTURED_PUBLIC_SOURCE_UNREVIEWED',
            'publication_or_update_date':'UNKNOWN','access_date':source.get('retrieved_at','UNKNOWN')[:10],
            'geography':'UNKNOWN','accessibility_status':'DIRECT_PAGE' if source['status']=='PAGE_CAPTURED_NOT_CLAIM_VERIFIED' else 'INACCESSIBLE',
            'capture_hash':source.get('body_sha256')})
    excerpts={e['path']:e['text'] for e in result.get('source_excerpts',[])}
    for finding in findings:
        url=finding.get('source_url');quote=finding.get('quote')
        if isinstance(quote,str) and len(quote)>=20 and quote in excerpts.get(url,''):
            pool.append({'source_id':source_ids[url],'quote':quote,'interpretation':finding.get('interpretation',''),
                         'category':finding.get('category'),'candidate_relevance':'NOT_VERIFIED'})
    for name in names[:3]:
        cid='R-'+hashlib.sha256(name.strip().lower().encode()).hexdigest()[:14]
        ledger['candidates'].append({'candidate_id':cid,'name':name,'product_type':'RESEARCH_PROPOSAL_SCOPE_UNCONFIRMED',
            'current_status':'VALIDATE','recommendation':'VALIDATE','approval_state':'HUMAN_APPROVAL_REQUIRED'})
        # Shared pool is not copied into candidate claims: relevance needs separate review.
        for letter,rule in rules.items():
            ledger['gates'].append({'gap_id':f'G-{cid}-{letter}','candidate_id':cid,'required_evidence':rule,
                'gate_status':'OPEN','blocker_reason':'Candidate-specific verified evidence missing; shared research is not a gate pass',
                'evidence_claim_ids':[]})
    assessments=assess_ledger(ledger)
    return {'ledger':ledger,'ledger_hash':hashlib.sha256(json.dumps(ledger,sort_keys=True).encode()).hexdigest(),
            'assessments':assessments,'shared_evidence_pool':pool,'contract_hash':hashlib.sha256(contract.encode()).hexdigest(),
            'classification':'RESEARCH_CANDIDATE_INTAKE_NOT_CANONICAL_LEDGER_MUTATION',
            'next_action':'Select a specific candidate scope and prepare its validation protocol; no automatic buyer contact or build',
            'needs_candidate_clarification':not names}
