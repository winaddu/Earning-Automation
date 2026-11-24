import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from my_agent.research import public_target, research

class ResearchTests(unittest.TestCase):
    def test_local_and_mixed_dns_blocked(self):
        for address in ['127.0.0.1', '10.0.0.1', '169.254.169.254', '::1']:
            with patch('my_agent.research.socket.getaddrinfo', return_value=[(0,0,0,'',(address,443))]):
                with self.assertRaises(ValueError): public_target('https://example.com')
        for url in ['http://example.com', 'https://user:pass@example.com', 'https://example.com:8443']:
            with self.assertRaises(ValueError): public_target(url)

    def test_quotes_errors_and_no_build_authority(self):
        text = 'Actual public product listing with a monthly price of ten dollars.'
        def fetch(url):
            if url.endswith('/denied'): raise ValueError('HTTP 403')
            return dict(url=url, retrieved_at='test', status='PAGE_CAPTURED_NOT_CLAIM_VERIFIED', text=text)
        brief = {'idea':'A test product', 'sources':[
            {'url':'https://example.com/a','category':'price','excerpt':text},
            {'url':'https://example.com/b','category':'demand','excerpt':'Fabricated buyer transactions never found here'},
            {'url':'https://example.com/denied','category':'cost'}]}
        with tempfile.TemporaryDirectory() as d:
            run,result=research(brief,d,fetch)
            self.assertEqual(result['outcome'],'VALIDATE_MORE')
            self.assertIsNone(result['build_handoff'])
            self.assertIn('demand',result['missing_reviewed_categories'])
            self.assertNotIn('price',result['missing_reviewed_categories'])
            self.assertEqual(result['sources'][2]['status'],'INACCESSIBLE')
            self.assertEqual(json.loads((run/'S1.json').read_text())['text'],text)
            self.assertFalse(result['external_actions_enabled'])

class InvestigationTests(unittest.TestCase):
    def test_follows_specific_gaps_deduplicates_and_stops(self):
        from my_agent.research import investigate
        calls=[]
        def discover(query):
            calls.append(query)
            sources=[{'url':'https://example.com/a','category':'price'}]
            if len(calls)==2:sources.append({'url':'https://example.org/b','category':'demand'})
            return {'sources':sources,'status':'SEARCH_LEADS_NOT_VERIFIED'}
        def collect(brief,root):
            return research(brief,root,lambda url:{'url':url,'retrieved_at':'test','status':'PAGE_CAPTURED_NOT_CLAIM_VERIFIED','text':'Public listing has a price, but no actual customer transactions.'})
        def audit(idea,excerpts):
            return {'status':'MODEL_REVIEW_NOT_MARKET_VERIFICATION','findings':[], 'missing_questions':['Find actual buyer transactions, not listings.'],'candidate_options':[]}
        with tempfile.TemporaryDirectory() as root:
            path,result=investigate('Example product',root,discover,audit,collect)
            self.assertEqual(len(calls),2)
            self.assertIn('actual buyer transactions',calls[1])
            self.assertEqual(len(result['sources']),2)
            self.assertEqual(len({s['id'] for s in result['sources']}),2)
            self.assertEqual(result['investigation']['stop_reason'],'ROUND_LIMIT_REACHED')
            self.assertFalse(result['investigation']['market_claims_verified'])
            self.assertIsNone(result['build_handoff'])
            self.assertTrue((path/'report.json').exists())

    def test_no_new_sources_stops_without_inventing_success(self):
        from my_agent.research import investigate
        discovery=lambda query:{'sources':[{'url':'https://example.com','category':'price'}]}
        def collect(brief,root):
            return research(brief,root,lambda url:{'url':url,'status':'PAGE_CAPTURED_NOT_CLAIM_VERIFIED','text':'Listing text is not proof of customer demand or profitability.'})
        audit=lambda idea,excerpts:{'status':'MODEL_REVIEW_NOT_MARKET_VERIFICATION','findings':[],'missing_questions':['Actual sales?'],'candidate_options':[]}
        with tempfile.TemporaryDirectory() as root:
            _,result=investigate('test',root,discovery,audit,collect)
            self.assertEqual(result['investigation']['stop_reason'],'NO_NEW_SOURCES')
            self.assertEqual(result['outcome'],'VALIDATE_MORE')
