from datetime import datetime,timezone,timedelta
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from my_agent.runtime import Runtime
from my_agent.operations import Operations
from my_agent.approvals import Approvals

class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.rt=Runtime(Path(self.tmp.name)/'state.sqlite3')
        self.ops=Operations(self.rt);self.task,_=self.ops.intake('Test approved artifact procedure')
        self.ops.assess(self.task,{'idea':'test','sources':[]});self.queue=Approvals(self.rt)
        self.payload={'type':'download_bundle','files':[{'name':'sample.csv','content':'Item,Qty\nTest,1\n'}]}
    def tearDown(self):self.rt.close();self.tmp.cleanup()
    def intent(self):
        # Synthetic qualification only inside this test. Real candidates stay blocked.
        with patch('my_agent.approvals.build_handoff',return_value={'candidate_id':'TEST_ONLY'}):
            return self.queue.request(self.task['task_id'],'build','TEST_ONLY','local_download_bundle',self.payload)
    def test_real_unqualified_candidate_cannot_request_approval(self):
        with self.assertRaises(ValueError):self.queue.request(self.task['task_id'],'build','F5','local_download_bundle',self.payload)
    def test_approve_once_dispatch_and_idempotent_replay(self):
        intent=self.intent()
        with self.assertRaises(ValueError):self.queue.decide(intent['id'],'wrong',True)
        self.queue.decide(intent['id'],intent['payload_hash'],True)
        first=self.queue.dispatch(intent['id'],intent['payload_hash'])
        second=self.queue.dispatch(intent['id'],intent['payload_hash'])
        self.assertEqual(first,second);self.assertTrue(Path(first['artifact']).exists())
        self.assertEqual(self.queue.get(intent['id'])['state'],'CONSUMED')
    def test_revoked_and_expired_approval_cannot_execute(self):
        intent=self.intent();self.queue.decide(intent['id'],intent['payload_hash'],False)
        with self.assertRaises(ValueError):self.queue.dispatch(intent['id'],intent['payload_hash'])
        intent=self.intent();intent['expires_at']=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat()
        with self.rt.db:self.rt.db.execute('UPDATE approval_intents SET record=? WHERE id=?',(json.dumps(intent),intent['id']))
        with self.assertRaises(ValueError):self.queue.decide(intent['id'],intent['payload_hash'],True)

    def test_spec_generation_dispatch_is_once_and_sandbox_checked(self):
        payload={'type':'python_project_spec','specification':'Internal test fixture only'}
        with patch('my_agent.approvals.build_handoff',return_value={'candidate_id':'TEST_ONLY'}):
            intent=self.queue.request(self.task['task_id'],'build','TEST_ONLY','local_python_project',payload)
        self.queue.decide(intent['id'],intent['payload_hash'],True)
        generated={'type':'python_project','files':[{'name':'app.py','content':'def add(a,b): return a+b\n'},
            {'name':'test_app.py','content':'import unittest\nfrom app import add\nclass Check(unittest.TestCase):\n def test_add(self): self.assertEqual(add(2,3),5)\n'}]}
        with patch('my_agent.codex_model.generate_project',return_value=generated) as generator:
            result=self.queue.dispatch(intent['id'],intent['payload_hash'])
            again=self.queue.dispatch(intent['id'],intent['payload_hash'])
        generator.assert_called_once()
        self.assertEqual(result,again)
        self.assertEqual(result['package_qa']['status'],'PACKAGE_TESTS_PASS')
