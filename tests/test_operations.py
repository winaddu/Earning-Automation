import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from my_agent.operations import Operations, knowledge, economics, BLUEPRINT
from my_agent.runtime import Runtime

class OperationsTests(unittest.TestCase):
    def test_knowledge_attaches_canonical_and_plan_with_identity(self):
        context,hashes=knowledge('payment delivery approval')
        self.assertIn(BLUEPRINT,hashes)
        from my_agent.operations import CONTRACT
        from my_agent.runtime import ROOT
        self.assertEqual(next(x['text'] for x in context if x['path']==CONTRACT),(ROOT/CONTRACT).read_text())
        self.assertTrue(any(x['classification']=='CANONICAL_DECISION_RULES' for x in context))
        self.assertTrue(any(x['classification']=='OWNER_REVIEW_PLAN_NOT_ACTION_AUTHORITY' for x in context))

    def test_new_research_cannot_grant_approval_or_dispatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            rt=Runtime(Path(tmp)/'state.sqlite3');ops=Operations(rt)
            record,_=ops.intake('Find promising products')
            result=ops.assess(record,{'idea':'new product','sources':[],'outcome':'BUILD_ELIGIBLE','approval':'APPROVED'})
            self.assertEqual(result['new_research']['outcome'],'VALIDATE_MORE')
            self.assertEqual(result['approval'],'NOT_REQUESTED')
            self.assertEqual(result['stages']['product_build'],'BLOCKED_PREREQUISITES')
            for action in ('build','publish','charge','deliver'):
                self.assertEqual(ops.dispatch(record['task_id'],action)['outcome'],'DENIED')
            row=rt.db.execute('SELECT record FROM operations WHERE task_id=?',(record['task_id'],)).fetchone()
            self.assertEqual(json.loads(row['record'])['status'],'WAITING_EVIDENCE_AND_OWNER_SELECTION')
            rt.close()

    def test_changed_knowledge_blocks_assessment(self):
        with tempfile.TemporaryDirectory() as tmp:
            rt=Runtime(Path(tmp)/'state.sqlite3');ops=Operations(rt);record,_=ops.intake('Research')
            with patch('my_agent.operations.knowledge',return_value=([],{'changed':'identity'})):
                with self.assertRaises(ValueError):ops.assess(record,{'idea':'test','sources':[]})
            self.assertEqual(record['status'],'BLOCKED_KNOWLEDGE_CHANGED');rt.close()

    def test_unknown_cost_not_zeroed_and_estimate_not_profit(self):
        self.assertIsNone(economics({'price':10,'currency':'USD'})['net_receipt'])
        scenario={k:0 for k in ('platform_fee','processor_fee','payout_fee','fx_cost','bank_cost','per_sale_cost','tax','refund_reserve')}
        scenario.update(price=10,platform_fee=1,currency='USD',evidence_refs=['scenario-input-not-independent-proof'])
        result=economics(scenario)
        self.assertEqual(result['net_receipt'],'9.00');self.assertFalse(result['profit_verified'])
        with self.assertRaises(ValueError):economics(scenario|{'tax':float('nan')})
