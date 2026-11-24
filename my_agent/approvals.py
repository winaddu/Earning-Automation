"""Owner approval is tied to one exact payload; unavailable adapters never succeed."""
from datetime import datetime,timezone,timedelta
import hashlib
import json
import uuid
from pathlib import Path
from .operations import knowledge
from tools.select_opportunity import build_handoff, assess_ledger


def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


class Approvals:
    def __init__(self,runtime):
        self.rt=runtime
        runtime.db.execute('CREATE TABLE IF NOT EXISTS approval_intents (id TEXT PRIMARY KEY, task_id TEXT NOT NULL, record TEXT NOT NULL)')
        runtime.db.commit()

    def current(self,task_id):
        saved={s['path']:s['sha256'] for s in self.rt.get(task_id)['sources']}
        current={name:source['sha256'] for name,source in self.rt._capture().items()}
        if saved!=current:raise ValueError('Canonical source changed; approval blocked')

    def request(self,task_id,action,candidate_id,target,payload):
        if action not in ('build','publish','deliver'):raise ValueError('Unsupported action')
        if not isinstance(target,str) or not target.strip() or len(target)>500 or not isinstance(payload,dict):raise ValueError('Invalid exact target/payload')
        row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(task_id,)).fetchone()
        if not row:raise ValueError('Unknown operation')
        operation=json.loads(row['record'])
        self.current(task_id)
        _,hashes=knowledge(operation['owner_request'],self.rt.root)
        if hashes!=operation['knowledge_hashes']:raise ValueError('Changed knowledge blocks approval')
        assessment=self.rt.run(task_id)
        if assessment['status']!='COMPLETED':raise ValueError('Assessment blocked')
        candidate_ledger=operation.get('new_candidate_intake',{}).get('ledger')
        is_new=bool(candidate_ledger and any(c['candidate_id']==candidate_id for c in candidate_ledger['candidates']))
        assessed=assess_ledger(candidate_ledger) if is_new else assessment['result']['assessments']
        handoff=build_handoff(assessed,candidate_id)
        if not handoff:raise ValueError('Eligible owner-selected candidate required')
        if action!='build':raise ValueError('Publishing/delivery require exact build, QA and route evidence; adapter not ready')
        record={'id':str(uuid.uuid4()),'task_id':task_id,'action':action,'candidate_id':candidate_id,
            'target':target,'payload':payload,'payload_hash':digest(payload),'knowledge_hashes':hashes,
            'expires_at':(datetime.now(timezone.utc)+timedelta(minutes=10)).isoformat(),
            'state':'PENDING','outcome':'NOT_ATTEMPTED',
            'candidate_ledger_hash':digest(candidate_ledger) if is_new else None}
        with self.rt.db:self.rt.db.execute('INSERT INTO approval_intents VALUES (?,?,?)',(record['id'],task_id,json.dumps(record)))
        return record

    def request_internal_experiment(self,task_id,payload,owner_authority):
        # Deliberately not exposed to the chat model or HTTP request endpoint.
        if owner_authority!='OWNER_EXPLICIT_LOCAL_PRODUCT_EXPERIMENT_2026_11_22':raise ValueError('Explicit scoped experiment authority required')
        if payload.get('type') not in ('static_web_project_spec','static_web_project'):raise ValueError('Only local static product experiment supported')
        if payload['type']=='static_web_project_spec' and not isinstance(payload.get('specification'),str):raise ValueError('Invalid experimental specification')
        row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(task_id,)).fetchone()
        if not row:raise ValueError('Unknown operation')
        operation=json.loads(row['record']);self.current(task_id)
        _,hashes=knowledge(operation['owner_request'],self.rt.root)
        record={'id':str(uuid.uuid4()),'task_id':task_id,'action':'experimental_build','candidate_id':'LOCAL_INVOICE_CHECKER_EXPERIMENT',
            'target':'local_static_web_project','payload':payload,'payload_hash':digest(payload),'knowledge_hashes':hashes,
            'expires_at':(datetime.now(timezone.utc)+timedelta(minutes=20)).isoformat(),'state':'PENDING','outcome':'NOT_ATTEMPTED',
            'authority':owner_authority,'market_eligibility':'NOT_GRANTED','external_actions_authorized':False}
        with self.rt.db:self.rt.db.execute('INSERT INTO approval_intents VALUES (?,?,?)',(record['id'],task_id,json.dumps(record)))
        return record

    def get(self,intent_id):
        row=self.rt.db.execute('SELECT record FROM approval_intents WHERE id=?',(intent_id,)).fetchone()
        if not row:raise ValueError('Unknown approval')
        return json.loads(row['record'])

    def decide(self,intent_id,payload_hash,approve):
        if not isinstance(approve,bool):raise ValueError('Explicit approval/revocation required')
        self.rt.db.execute('BEGIN IMMEDIATE')
        try:
            record=self.get(intent_id)
            if record['payload_hash']!=payload_hash:raise ValueError('Payload mismatch')
            if datetime.fromisoformat(record['expires_at'])<=datetime.now(timezone.utc):raise ValueError('Approval expired')
            if record['state'] not in ('PENDING','GRANTED'):raise ValueError('Approval no longer active')
            record['state']='GRANTED' if approve else 'REVOKED'
            record['decided_at']=datetime.now(timezone.utc).isoformat()
            if approve:
                row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(record['task_id'],)).fetchone()
                operation=json.loads(row['record'])
                operation['approval']=record['id']
                if record['action']=='experimental_build':
                    operation['experimental_selection']=record['candidate_id']
                    operation['stages']['eligibility_owner_selection']='NOT_GRANTED_INTERNAL_EXPERIMENT_ONLY'
                else:
                    operation['selected_product']=record['candidate_id']
                    operation['stages']['eligibility_owner_selection']='ELIGIBLE_OWNER_SELECTED'
                operation['stages']['product_build']='OWNER_APPROVED_PENDING_DISPATCH'
                self.rt.db.execute('UPDATE operations SET record=? WHERE task_id=?',(json.dumps(operation),record['task_id']))
            self.rt.db.execute('UPDATE approval_intents SET record=? WHERE id=?',(json.dumps(record),intent_id));self.rt.db.commit()
            return record
        except BaseException:self.rt.db.rollback();raise

    def dispatch(self,intent_id,payload_hash):
        self.rt.db.execute('BEGIN IMMEDIATE')
        try:
            record=self.get(intent_id)
            if record['payload_hash']!=payload_hash:raise ValueError('Payload mismatch')
            if record['state']=='CONSUMED':
                self.rt.db.commit();return record['result']
            if record['state']!='GRANTED' or record['payload_hash']!=payload_hash or datetime.fromisoformat(record['expires_at'])<=datetime.now(timezone.utc):raise ValueError('Matching unexpired owner approval required')
            row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(record['task_id'],)).fetchone()
            operation=json.loads(row['record'])
            if record.get('candidate_ledger_hash') is not None and digest(operation.get('new_candidate_intake',{}).get('ledger'))!=record['candidate_ledger_hash']:raise ValueError('Candidate evidence changed since approval')
            self.current(record['task_id'])
            _,hashes=knowledge(operation['owner_request'],self.rt.root)
            if hashes!=record['knowledge_hashes']:raise ValueError('Knowledge changed since approval')
            if record['action'] not in ('build','experimental_build') or record['target'] not in ('local_download_bundle','local_python_project','local_static_web_project'):
                self.rt.db.commit();return {'outcome':'NOT_ATTEMPTED','reason':'EXECUTOR_NOT_CONFIGURED','external_calls':0}
            expected='static_web_project' if record['target']=='local_static_web_project' else 'python_project' if record['target']=='local_python_project' else 'download_bundle'
            dbpath=self.rt.db.execute('PRAGMA database_list').fetchone()[2]
            root=Path(dbpath).parent/'artifacts'
            if (root/intent_id).exists():
                self.rt.db.commit();return {'outcome':'UNKNOWN','reason':'Reconcile existing artifact before retry','external_calls':0}
            generated=None
            if record['target']=='local_static_web_project' and record['payload'].get('type')=='static_web_project_spec':
                from .codex_model import generate_static_product
                generated=generate_static_product(record['payload']['specification'])
            elif record['target']=='local_python_project' and record['payload'].get('type')=='python_project_spec':
                from .codex_model import generate_project
                try:generated=generate_project(record['payload'].get('specification'))
                except ValueError:
                    result={'outcome':'NOT_ATTEMPTED','reason':'CODE_GENERATION_FAILED','external_calls':0}
                    record.update(state='CONSUMED',outcome=result['outcome'],result=result)
                    self.rt.db.execute('UPDATE approval_intents SET record=? WHERE id=?',(json.dumps(record),intent_id));self.rt.db.commit();return result
            elif record['payload'].get('type')!=expected:raise ValueError('Approved target/payload mismatch')
            from .artifacts import build_bundle
            dbpath=self.rt.db.execute('PRAGMA database_list').fetchone()[2]
            root=Path(dbpath).parent/'artifacts'
            # Artifact identity is stable; interrupted dispatch is UNKNOWN, never blindly retried.
            if (root/intent_id).exists():
                self.rt.db.commit();return {'outcome':'UNKNOWN','reason':'Artifact exists without recorded completion; reconcile first','external_calls':0}
            result=build_bundle(generated or record['payload'],root,intent_id)
            record.update(state='CONSUMED',outcome=result['outcome'],result=result)
            operation['build_result']=result
            operation['stages']['product_build']=result['outcome']
            operation['stages']['independent_qa']='NOT_RUN_PACKAGE_CHECKS_ONLY'
            operation['status']='OWNER_REVIEW_ARTIFACT_NOT_LAUNCH_READY'
            self.rt.db.execute('UPDATE operations SET record=? WHERE task_id=?',(json.dumps(operation),record['task_id']))
            self.rt.db.execute('UPDATE approval_intents SET record=? WHERE id=?',(json.dumps(record),intent_id))
            self.rt.db.commit();return result
        except BaseException:self.rt.db.rollback();raise
