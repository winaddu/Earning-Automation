"""Versioned local download bundles. No generated commands or code execution."""
import csv
import hashlib
import io
import json
from pathlib import Path
import uuid
import zipfile


def build_bundle(payload,root,build_id):
    if str(uuid.UUID(build_id))!=build_id:raise ValueError('Invalid build identity')
    files=payload.get('files')
    software=payload.get('type')=='python_project'
    webapp=payload.get('type')=='static_web_project'
    if payload.get('type') not in ('download_bundle','python_project','static_web_project') or not isinstance(files,list) or not 1<=len(files)<=10:
        raise ValueError('Supported build: 1–10 text/CSV/JSON/Markdown files')
    normalized=[];names=set();total=0
    for item in files:
        name=item.get('name','');content=item.get('content')
        if (not isinstance(name,str) or Path(name).name!=name or '/' in name or '\\' in name
                or not name or name.startswith('.') or Path(name).suffix.lower() not in (('.txt','.md','.csv','.json','.py') if software else ('.txt','.md','.csv','.json','.html','.js','.css') if webapp else ('.txt','.md','.csv','.json')) or name in names):raise ValueError('Unsafe/duplicate/unsupported filename')
        if not isinstance(content,str) or not content.strip():raise ValueError('Nonempty text required')
        if name.endswith('.py'):compile(content,name,'exec')
        raw=content.encode();total+=len(raw)
        if total>100000:raise ValueError('Build size limit')
        if name.endswith('.json'):json.loads(content)
        if name.endswith('.csv'):
            rows=list(csv.reader(io.StringIO(content)))
            if not rows or any(len(row)!=len(rows[0]) for row in rows):raise ValueError('Inconsistent CSV columns')
        normalized.append((name,raw));names.add(name)
    if software and not any(name.startswith('test_') and name.endswith('.py') for name in names):raise ValueError('Python project requires tests')
    if webapp and ('index.html' not in names or not any(n.startswith('test_') and n.endswith('.js') for n in names)):raise ValueError('Web app requires index.html and JavaScript tests')
    root=Path(root)
    if root.is_symlink():raise ValueError('Unsafe artifact root')
    directory=root/build_id;directory.mkdir(parents=True,mode=0o700,exist_ok=False)
    manifest=[]
    for name,raw in normalized:
        path=directory/name
        with path.open('xb') as stream:stream.write(raw)
        path.chmod(0o600)
        manifest.append({'name':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
    archive=directory/'product.zip'
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as bundle:
        for file in manifest:bundle.write(directory/file['name'],file['name'])
    archive.chmod(0o600)
    with zipfile.ZipFile(archive) as bundle:
        for file in manifest:
            if hashlib.sha256(bundle.read(file['name'])).hexdigest()!=file['sha256']:raise ValueError('Archive readback mismatch')
    result={'outcome':'VERIFIED_LOCAL_ARTIFACT_CREATED','artifact':str(archive),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
            'files':manifest,'checks':['formats','no traversal','archive content hash readback'],
            'independent_product_qa':'NOT_RUN','rights_and_buyer_acceptance':'NOT_VERIFIED','published':False,'payment_received':False}
    if software:
        from .software import check_python_project
        result['package_qa']=check_python_project(directory)
        if result['package_qa']['status']!='PACKAGE_TESTS_PASS':result['outcome']='ARTIFACT_CREATED_QA_BLOCKED_OR_FAILED'
    if webapp:
        from .software import check_node_project
        result['package_qa']=check_node_project(directory)
        if result['package_qa']['status']!='PACKAGE_TESTS_PASS':result['outcome']='ARTIFACT_CREATED_QA_BLOCKED_OR_FAILED'
    (directory/'manifest.json').write_text(json.dumps(result,indent=2))
    return result
