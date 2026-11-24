"""Real loopback HTTP checks; no provider request or paid tool call."""
from http.client import HTTPConnection
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch
from my_agent.web import make_server, model_answer


class WebTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.key='test-key-'+('x'*48)
        self.server=make_server(Path(self.tmp.name)/'state.sqlite3',self.key)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.port=self.server.server_port
        self.origin=f'http://127.0.0.1:{self.port}'
        self.cookie=None

    def tearDown(self):
        self.server.shutdown();self.server.server_close();self.thread.join();self.tmp.cleanup()

    def request(self,path,data=None,origin=True,host=None):
        c=HTTPConnection('127.0.0.1',self.port,timeout=5)
        headers={'Content-Type':'application/json'}
        if origin:headers['Origin']=self.origin if origin is True else origin
        if self.cookie:headers['Cookie']=self.cookie
        if host:headers['Host']=host
        c.request('GET' if data is None else 'POST',path,body=None if data is None else json.dumps(data),headers=headers)
        r=c.getresponse();body=r.read();result=(r.status,body,dict(r.getheaders()));c.close();return result

    def login(self):
        status,_,headers=self.request('/api/login',{'key':self.key})
        self.assertEqual(status,200);self.cookie=headers['Set-Cookie'].split(';')[0]
        self.assertIn('HttpOnly',headers['Set-Cookie']);self.assertIn('SameSite=Strict',headers['Set-Cookie'])

    def test_unauthorized_requests_fail(self):
        self.assertEqual(self.request('/api/state')[0],401)
        self.assertEqual(self.request('/api/tasks',{'goal':'x'})[0],401)
        self.assertEqual(self.request('/api/login',{'key':'wrong'})[0],401)

    def test_origin_and_host_checks(self):
        self.assertEqual(self.request('/api/login',{'key':self.key},origin='https://evil.invalid')[0],403)
        self.assertEqual(self.request('/api/login',{'key':self.key},origin=False)[0],403)
        self.assertEqual(self.request('/api/state',host='evil.invalid')[0],403)

    def test_real_task_source_and_note_flow(self):
        self.login()
        status,body,_=self.request('/api/tasks',{'goal':'Saved evidence'})
        self.assertEqual(status,200);task=json.loads(body)['id']
        status,body,_=self.request('/api/resume',{'task_id':task});result=json.loads(body)
        self.assertEqual(result['status'],'COMPLETED');self.assertIsNone(result['result']['product_build_handoff'])
        self.assertFalse(result['external_actions_enabled'])
        status,body,_=self.request('/api/search',{'task_id':task,'query':'BUILD_ELIGIBLE'})
        self.assertTrue(json.loads(body)['excerpts'])
        self.assertEqual(self.request('/api/notes',{'body':'<script>not executed</script>'})[0],200)
        state=json.loads(self.request('/api/state')[1]);self.assertEqual(state['notes'][0]['classification'],'OWNER_NOTE_UNVERIFIED')
        self.assertEqual(self.request('/api/publish',{})[0],404)

    def test_research_requires_login_and_persists(self):
        self.assertEqual(self.request('/api/research',{'idea':'x','sources':[]})[0],401)
        self.login()
        report={'idea':'test','sources':[],'outcome':'VALIDATE_MORE','build_handoff':None}
        with patch('my_agent.web.research',return_value=(Path(self.tmp.name),report)) as collect:
            status,body,_=self.request('/api/research',{'idea':'test','sources':[]})
            self.assertEqual(status,200)
            self.assertIsNone(json.loads(body)['build_handoff'])
            collect.assert_called_once()
        self.assertEqual(json.loads(self.request('/api/state')[1])['research_runs'][0]['idea'],'test')

    def test_auto_discovery_is_explicit_and_provider_gated(self):
        self.login()
        with patch.dict(os.environ,{},clear=True),patch('my_agent.codex_model.discover') as discover:
            self.assertEqual(self.request('/api/research',{'idea':'test','discover':True})[0],409)
            discover.assert_not_called()
        report={'idea':'test','sources':[],'outcome':'VALIDATE_MORE','build_handoff':None}
        discovery={'sources':[{'url':'https://example.com','category':'competition'}],'status':'SEARCH_LEADS_NOT_VERIFIED'}
        with patch.dict(os.environ,{'HERMES_LLM_ENABLED':'1','HERMES_LLM_PROVIDER':'codex'}),patch('my_agent.codex_model.discover',return_value=discovery),patch('my_agent.web.research',return_value=(Path(self.tmp.name),report)) as collect:
            self.assertEqual(self.request('/api/research',{'idea':'test','discover':True})[0],200)
            self.assertEqual(collect.call_args.args[0]['discovery']['status'],'SEARCH_LEADS_NOT_VERIFIED')

    def test_agent_discussion_saves_conversation_without_search(self):
        self.assertEqual(self.request('/api/agent',{'message':'Hello','mode':'discuss'})[0],401)
        self.login()
        with patch('my_agent.web.model_answer',return_value={'status':'MODEL_RESPONSE_UNVERIFIED','answer':'Demand abhi unknown hai.'}),patch('my_agent.codex_model.discover') as discover:
            status,body,_=self.request('/api/agent',{'message':'Result samjhao','mode':'discuss'})
            self.assertEqual(status,200);self.assertEqual(json.loads(body)['reply'],'Demand abhi unknown hai.')
            discover.assert_not_called()
        history=json.loads(self.request('/api/state')[1])['agent_messages']
        self.assertEqual([x['role'] for x in history],['user','assistant'])
        self.assertEqual(self.request('/api/agent',{'message':'publish','mode':'publish'})[0],400)

    def test_normal_chat_always_starts_fresh_discovery(self):
        self.login()
        report={'idea':'current question','sources':[],'source_excerpts':[],'outcome':'VALIDATE_MORE','build_handoff':None}
        found={'sources':[{'url':'https://example.com','category':'price'}],'status':'SEARCH_LEADS_NOT_VERIFIED'}
        with patch.dict(os.environ,{'HERMES_LLM_ENABLED':'1','HERMES_LLM_PROVIDER':'codex'}),patch('my_agent.codex_model.discover',return_value=found) as discover,patch('my_agent.web.research',return_value=(Path(self.tmp.name),report)) as capture,patch('my_agent.web.model_answer',return_value={'status':'MODEL_RESPONSE_UNVERIFIED','answer':'New source capture, not verified demand.'}):
            for _ in range(2):
                self.assertEqual(self.request('/api/agent',{'message':'current question','mode':'auto'})[0],200)
            self.assertEqual(discover.call_count,2)
            self.assertEqual(capture.call_count,2)

    def test_completed_artifact_download_is_authenticated_and_hash_checked(self):
        from my_agent.artifacts import build_bundle
        import uuid,sqlite3
        identity=str(uuid.uuid4())
        result=build_bundle({'type':'download_bundle','files':[{'name':'example.csv','content':'item,qty\nexample,1\n'}]},Path(self.tmp.name)/'artifacts',identity)
        from contextlib import closing
        with closing(sqlite3.connect(Path(self.tmp.name)/'state.sqlite3')) as db:
            db.execute('INSERT INTO approval_intents VALUES (?,?,?)',(identity,'fixture',json.dumps({'id':identity,'state':'CONSUMED','result':result})))
            db.commit()
        url='/api/artifact/'+identity
        self.assertEqual(self.request(url)[0],401)
        self.login();status,body,_=self.request(url)
        self.assertEqual(status,200);self.assertTrue(body.startswith(b'PK'))
        with Path(result['artifact']).open('ab') as file:file.write(b'tampered')
        self.assertEqual(self.request(url)[0],404)

    def test_logout_invalidates_server_session(self):
        self.login();old=self.cookie
        self.assertEqual(self.request('/api/logout',{})[0],200)
        self.cookie=old;self.assertEqual(self.request('/api/state')[0],401)

    def test_no_model_call_without_explicit_configuration(self):
        with patch.dict(os.environ,{},clear=True),patch('urllib.request.build_opener') as network:
            result=model_answer('test',[])
            self.assertEqual(result['status'],'NOT_CONFIGURED');network.assert_not_called()

    def test_html_safety_and_no_secrets_in_status(self):
        self.login()
        _,body,headers=self.request('/')
        self.assertIn('frame-ancestors',headers['Content-Security-Policy'])
        self.assertNotIn(self.key.encode(),body)
        self.assertNotIn(self.key.encode(),self.request('/api/state')[1])
        app=(Path(__file__).parents[1]/'my_agent/static/app.js').read_text()
        self.assertNotIn('innerHTML',app)


if __name__=='__main__':unittest.main()
