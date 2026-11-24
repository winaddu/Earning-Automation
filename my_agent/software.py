"""Run generated Python checks inside a no-network, no-home-files sandbox."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile

RUNNER="""import os,resource,sys,unittest
resource.setrlimit(resource.RLIMIT_CPU,(8,8))
resource.setrlimit(resource.RLIMIT_AS,(268435456,268435456))
resource.setrlimit(resource.RLIMIT_FSIZE,(1048576,1048576))
resource.setrlimit(resource.RLIMIT_NOFILE,(64,64))
resource.setrlimit(resource.RLIMIT_NPROC,(64,64))
sys.dont_write_bytecode=True
sys.path.insert(0,'/work')
suite=unittest.defaultTestLoader.discover('/work',pattern='test_*.py')
count=suite.countTestCases()
if count==0: print('No tests discovered');sys.exit(3)
result=unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
"""


def check_python_project(directory):
    directory=Path(directory).resolve()
    if not shutil.which('bwrap'):return {'status':'BLOCKED','reason':'Isolated runner unavailable'}
    if not list(directory.glob('test_*.py')):return {'status':'BLOCKED','reason':'No runnable test files'}
    command=['bwrap','--unshare-all','--die-with-parent','--new-session',
             '--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64',
             '--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(directory),'/work',
             '--chdir','/work','/usr/bin/python3','-I','-B','-c',RUNNER]
    with tempfile.TemporaryFile() as log:
        try:
            result=subprocess.run(command,stdin=subprocess.DEVNULL,stdout=log,stderr=log,
                timeout=20,env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},start_new_session=True)
            log.seek(0);output=log.read(8000).decode(errors='replace')
            return {'status':'PACKAGE_TESTS_PASS' if result.returncode==0 else 'PACKAGE_TESTS_FAIL',
                    'exit_code':result.returncode,'output':output,
                    'isolation':'No network, no home mounts, readonly project, resource limits',
                    'independent_product_qa':'NOT_RUN'}
        except (OSError,subprocess.TimeoutExpired):
            return {'status':'BLOCKED','reason':'Isolated execution unavailable or timed out','independent_product_qa':'NOT_RUN'}


def check_node_project(directory, independent_tests=None):
    directory=Path(directory).resolve();node=shutil.which('node')
    if not node or not shutil.which('bwrap'):return {'status':'BLOCKED','reason':'Node or isolated runner unavailable'}
    tests=sorted(p.name for p in directory.glob('test_*.js'))
    if independent_tests is not None:tests=['/qa/acceptance.js']
    if not tests:return {'status':'BLOCKED','reason':'No JavaScript test files'}
    script="""import os,resource
resource.setrlimit(resource.RLIMIT_CPU,(12,12))
resource.setrlimit(resource.RLIMIT_AS,(4294967296,4294967296))
resource.setrlimit(resource.RLIMIT_FSIZE,(1048576,1048576))
resource.setrlimit(resource.RLIMIT_NOFILE,(128,128))
resource.setrlimit(resource.RLIMIT_NPROC,(128,128))
os.execv('/node',['/node','--max-old-space-size=128','--jitless','--test',*__import__('sys').argv[1:]])
"""
    command=['bwrap','--unshare-all','--die-with-parent','--new-session','--ro-bind','/usr','/usr',
        '--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev',
        '--tmpfs','/tmp','--ro-bind',node,'/node','--ro-bind',str(directory),'/work','--chdir','/work',
        '/usr/bin/python3','-I','-c',script,*tests]
    if independent_tests is not None:
        command[1:1]=['--dir','/qa','--ro-bind',str(Path(independent_tests).resolve()),'/qa/acceptance.js']
    with tempfile.TemporaryFile() as log:
        try:
            result=subprocess.run(command,stdin=subprocess.DEVNULL,stdout=log,stderr=log,timeout=30,
                env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},start_new_session=True)
            log.seek(0)
            return {'status':'PACKAGE_TESTS_PASS' if result.returncode==0 else 'PACKAGE_TESTS_FAIL',
                'exit_code':result.returncode,'output':log.read(12000).decode(errors='replace'),
                'isolation':'No network/home mounts; readonly app; Node heap/CPU/time/file limits',
                'independent_product_qa':'NOT_RUN'}
        except (OSError,subprocess.TimeoutExpired):return {'status':'BLOCKED','reason':'Isolated Node tests unavailable or timed out'}
