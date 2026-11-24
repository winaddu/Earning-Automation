import unittest
from my_agent.candidates import intake_research
from tools.select_opportunity import build_handoff

class CandidateIntakeTests(unittest.TestCase):
    def research(self):
        return {'idea':'Find tools','sources':[{'url':'https://example.com/offer','status':'PAGE_CAPTURED_NOT_CLAIM_VERIFIED','retrieved_at':'2026-11-22T00:00:00Z'}],
            'source_excerpts':[{'path':'https://example.com/offer','text':'An inventory tool is offered for ten dollars.'}],
            'investigation':{'rounds':[{'review':{'status':'MODEL_REVIEW_NOT_MARKET_VERIFICATION',
                'candidate_options':['Inventory helper'],'findings':[{'source_url':'https://example.com/offer','quote':'An inventory tool is offered for ten dollars.','category':'price','interpretation':'Observed offer only'}]}}]}}
    def test_new_candidate_gets_own_gates_without_market_pass(self):
        result=intake_research(self.research());candidate=result['assessments'][0]
        self.assertTrue(candidate['candidate_id'].startswith('R-'))
        self.assertEqual(set(candidate['blocking_gates']),set('ABCDEFGHIJ'))
        self.assertEqual(candidate['outcome'],'VALIDATE_MORE')
        self.assertEqual(len(result['shared_evidence_pool']),1)
        self.assertEqual(result['ledger']['claims'],[])
        with self.assertRaises(ValueError):build_handoff(result['assessments'],candidate['candidate_id'])
    def test_same_candidate_identity_and_no_fabricated_candidate(self):
        self.assertEqual(intake_research(self.research())['ledger_hash'],intake_research(self.research())['ledger_hash'])
        r=self.research();r['investigation']['rounds'][0]['review']['status']='PROVIDER_ERROR'
        self.assertTrue(intake_research(r)['needs_candidate_clarification'])
        self.assertEqual(intake_research(r)['assessments'],[])

    def test_validation_draft_never_grants_build_or_outreach(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from unittest.mock import patch
        from my_agent.runtime import Runtime
        from my_agent.operations import Operations
        with TemporaryDirectory() as root:
            rt=Runtime(Path(root)/'state.sqlite3');ops=Operations(rt)
            record,_=ops.intake('Check new product candidates');record=ops.assess(record,self.research())
            cid=record['new_candidate_intake']['assessments'][0]['candidate_id']
            with patch('my_agent.codex_model.draft_validation',return_value={'status':'DRAFT_UNAPPROVED','draft':{'narrow_scope':'Proposed scope','live_actions_authorized':True}}):
                plan=ops.select_for_validation(record['task_id'],cid)
            self.assertFalse(plan['live_actions_authorized'])
            self.assertEqual(plan['experiment_result'],'NOT_RUN')
            row=rt.db.execute('SELECT record FROM operations WHERE task_id=?',(record['task_id'],)).fetchone()
            import json
            self.assertIsNone(json.loads(row['record'])['selected_product'])
            rt.close()
