"""Blueprint-bound procedures. Documents describe work; code enforces boundaries."""
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import re
from .runtime import ROOT

BLUEPRINT='research/validation/planning/agentic_ai_build_documentation_pack_v3_3.md'
MANIFEST='research/validation/planning/documentation_v3_3_manifest.json'
CONTRACT='research/validation/validate_to_build_decision_contract_v1.md'
SPEC='research/MARKET_RESEARCH_SPEC.md'
STAGES=('intake','project_memory','market_research','validation_design','route_economics',
        'approved_experiment','eligibility_owner_selection','product_build','independent_qa',
        'listing_drafts','owner_launch_review','approved_publish','sales_delivery_measurement','improvement')


def knowledge(question, root=ROOT):
    """Only fixed project references; manifest mismatch blocks new work."""
    root=Path(root); blueprint=(root/BLUEPRINT).read_bytes()
    if hashlib.sha256(blueprint).hexdigest()!=json.loads((root/MANIFEST).read_text())['sha256']:
        raise ValueError('Blueprint identity changed; review required before continuing')
    excerpts=[]; identities={}
    terms=set(re.findall(r'[a-z]{4,}',question.lower()))
    for name in (CONTRACT,SPEC,BLUEPRINT):
        path=root/name
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):raise ValueError('Unsafe knowledge path')
        raw=path.read_bytes();identities[name]=hashlib.sha256(raw).hexdigest()
        if name==CONTRACT:
            excerpts.append({'path':name,'line':1,'text':raw.decode(),'classification':'CANONICAL_DECISION_RULES'})
            continue
        sections=re.split(r'(?m)(?=^## )',raw.decode())
        # Canonical rules always included; relevant plan sections supplement them.
        chosen=sorted(sections,key=lambda s:sum(t in s.lower() for t in terms),reverse=True)[:3]
        for section in chosen:
            start=raw.decode().find(section)
            excerpts.append({'path':name,'line':raw.decode()[:start].count('\n')+1,
                'text':section[:3200],'classification':'CANONICAL_DECISION_RULES' if name!=BLUEPRINT else 'OWNER_REVIEW_PLAN_NOT_ACTION_AUTHORITY'})
    return excerpts,identities


def economics(scenario):
    """Conditional unit receipt, never a future-profit prediction."""
    required=('price','platform_fee','processor_fee','payout_fee','fx_cost','bank_cost','per_sale_cost','tax','refund_reserve')
    missing=[k for k in (*required,'currency','evidence_refs') if scenario.get(k) is None]
    if missing or not scenario.get('evidence_refs') or not scenario.get('currency'):
        return {'status':'MISSING_INPUTS','missing':missing,'net_receipt':None}
    try:
        values={k:Decimal(str(scenario[k])) for k in required}
        if any(not v.is_finite() or v<0 for v in values.values()):raise ValueError('Invalid cost')
        receipt=values['price']-sum(values[k] for k in required if k!='price')
    except (InvalidOperation,ValueError):raise ValueError('Nonnegative finite price/costs required')
    return {'status':'CONDITIONAL_SCENARIO_NOT_VERIFIED','net_receipt':str(receipt.quantize(Decimal('.01'))),
            'currency':scenario['currency'],'evidence_refs':scenario['evidence_refs'],'profit_verified':False}


class Operations:
    def __init__(self,runtime):
        self.rt=runtime
        runtime.db.execute('CREATE TABLE IF NOT EXISTS operations (task_id TEXT PRIMARY KEY, record TEXT NOT NULL)')
        runtime.db.commit()

    def intake(self,message):
        context,hashes=knowledge(message,self.rt.root)
        task=self.rt.start(message)
        record={'task_id':task['id'],'owner_request':message,'knowledge_hashes':hashes,
                'stages':{name:'NOT_STARTED' for name in STAGES},'selected_product':None,
                'approval':'NOT_REQUESTED','dispatch':'DISABLED_NO_ADAPTER','market_claims_verified':False}
        record['stages'].update(intake='COMPLETE',project_memory='COMPLETE',market_research='RUNNING')
        self.save(record)
        return record,context

    def save(self,record):
        with self.rt.db:self.rt.db.execute('INSERT OR REPLACE INTO operations(task_id,record) VALUES (?,?)',
            (record['task_id'],json.dumps(record)))

    def assess(self,record,research_result):
        _,hashes=knowledge(record['owner_request'],self.rt.root)
        if hashes!=record['knowledge_hashes']:
            record['status']='BLOCKED_KNOWLEDGE_CHANGED';self.save(record)
            raise ValueError('Knowledge changed during task; no handoff')
        replay=self.rt.run(record['task_id'])
        if replay['status']!='COMPLETED':raise ValueError('Canonical assessment blocked')
        record['stages']['market_research']='CAPTURE_COMPLETE_CLAIM_REVIEW_PENDING'
        from .candidates import intake_research
        record['new_candidate_intake']=intake_research(research_result,self.rt.root)
        record['canonical_assessment']=replay['result']
        record['assessment_scope']='Legacy ledger replay and separate new research candidate ledger assessed by the same evaluator; originals unchanged'
        record['new_research']={'idea':research_result['idea'],'outcome':'VALIDATE_MORE',
            'source_count':len(research_result['sources']),
            'missing_questions':research_result.get('investigation',{}).get('rounds',[])[-1].get('review',{}).get('missing_questions',[]) if research_result.get('investigation',{}).get('rounds') else []}
        record['economics']=economics({})
        record['stages']['route_economics']='BLOCKED_MISSING_VERIFIED_INPUTS'
        record['stages']['validation_design']='NEEDS_CANDIDATE_SPECIFIC_PROTOCOL'
        for name in STAGES[5:]:record['stages'][name]='BLOCKED_PREREQUISITES'
        record['status']='WAITING_EVIDENCE_AND_OWNER_SELECTION'
        self.save(record)
        return record

    def select_for_validation(self,task_id,candidate_id):
        row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(task_id,)).fetchone()
        if not row:raise ValueError('Unknown operation')
        record=json.loads(row['record']);intake=record.get('new_candidate_intake',{})
        matches=[c for c in intake.get('ledger',{}).get('candidates',[]) if c['candidate_id']==candidate_id]
        if not matches:raise ValueError('Candidate not in this task')
        record['validation_selection']=candidate_id
        record['validation_protocol']={'candidate_id':candidate_id,'candidate_scope':matches[0]['name'],
            'status':'DRAFT_UNAPPROVED','purpose':'Check real buyer problem, differentiated need and willingness to pay',
            'required_before_execution':['Narrow buyer segment and exact offer','Candidate-specific measures and pass/fail rules',
                'Owner-approved outreach, privacy, price/refund terms and eligible payment route'],
            'live_actions_authorized':False,'experiment_result':'NOT_RUN'}
        context,hashes=knowledge(matches[0]['name'],self.rt.root)
        if hashes!=record['knowledge_hashes']:raise ValueError('Knowledge changed before protocol draft')
        from .codex_model import draft_validation
        context.append({'path':'candidate_evidence_pool','line':1,'text':json.dumps(intake.get('shared_evidence_pool',[]))[:16000]})
        drafted=draft_validation(matches[0]['name'],context)
        record['validation_protocol']['draft_status']=drafted['status']
        record['validation_protocol']['draft']=drafted['draft']
        record['validation_protocol']['version_hash']=hashlib.sha256(json.dumps(record['validation_protocol'],sort_keys=True).encode()).hexdigest()
        record['stages']['validation_design']='DRAFT_OWNER_REVIEW' if drafted['draft'] else 'BLOCKED_DRAFT_UNAVAILABLE'
        self.save(record);return record['validation_protocol']

    def dispatch(self,task_id,action):
        row=self.rt.db.execute('SELECT record FROM operations WHERE task_id=?',(task_id,)).fetchone()
        if not row:raise ValueError('Unknown operation')
        return self.rt.request_action(task_id,action)

    def fail(self,record):
        if record.get('status','').startswith('BLOCKED'):return
        record['status']='BLOCKED_RESEARCH_FAILED';record['stages']['market_research']='FAILED'
        self.save(record)
