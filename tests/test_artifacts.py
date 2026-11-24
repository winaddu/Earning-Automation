import tempfile
import unittest
import uuid
from pathlib import Path
from my_agent.artifacts import build_bundle

class ArtifactTests(unittest.TestCase):
    def test_real_bundle_and_readback(self):
        with tempfile.TemporaryDirectory() as root:
            result=build_bundle({'type':'download_bundle','files':[{'name':'stock.csv','content':'Item,Qty\nExample,3\n'},{'name':'Guide.md','content':'Example guide'}]},root,str(uuid.uuid4()))
            self.assertTrue(Path(result['artifact']).exists())
            self.assertEqual(result['independent_product_qa'],'NOT_RUN')
            self.assertFalse(result['published'])

    def test_no_traversal_executable_or_invalid_csv(self):
        with tempfile.TemporaryDirectory() as root:
            for name,content in [('../oops.txt','bad'),('script.py','print(1)'),('data.csv','a,b\n1\n')]:
                with self.assertRaises(ValueError):build_bundle({'type':'download_bundle','files':[{'name':name,'content':content}]},root,str(uuid.uuid4()))
            self.assertEqual(list(Path(root).iterdir()),[])

class SoftwareTests(unittest.TestCase):
    def test_real_isolated_python_tests_without_home_or_network(self):
        with tempfile.TemporaryDirectory() as root:
            result=build_bundle({'type':'python_project','files':[
                {'name':'app.py','content':'def total(items):\n    return sum(items)\n'},
                {'name':'test_app.py','content':'''import os,socket,unittest
from app import total
class Checks(unittest.TestCase):
 def test_total(self): self.assertEqual(total([2,3]),5)
 def test_home_hidden(self): self.assertFalse(os.path.exists('/home/admin-ubuntu'))
 def test_network_blocked(self):
  with self.assertRaises(OSError): socket.create_connection(('1.1.1.1',443),timeout=1)
'''}]},root,str(uuid.uuid4()))
            self.assertEqual(result['package_qa']['status'],'PACKAGE_TESTS_PASS',result['package_qa'])
            self.assertEqual(result['independent_product_qa'],'NOT_RUN')

    def test_test_failures_are_not_success(self):
        with tempfile.TemporaryDirectory() as root:
            result=build_bundle({'type':'python_project','files':[{'name':'test_failure.py','content':'import unittest\nclass Check(unittest.TestCase):\n def test_fail(self): self.assertEqual(1,2)\n'}]},root,str(uuid.uuid4()))
            self.assertEqual(result['package_qa']['status'],'PACKAGE_TESTS_FAIL')
            self.assertEqual(result['outcome'],'ARTIFACT_CREATED_QA_BLOCKED_OR_FAILED')

class RunnerUnavailableTests(unittest.TestCase):
    def test_no_unsandboxed_fallback(self):
        from unittest.mock import patch
        from my_agent.software import check_python_project
        with patch('my_agent.software.shutil.which',return_value=None),patch('my_agent.software.subprocess.run') as execute:
            result=check_python_project('.')
        self.assertEqual(result['status'],'BLOCKED');execute.assert_not_called()

class StaticWebTests(unittest.TestCase):
    def test_real_isolated_node_tests(self):
        with tempfile.TemporaryDirectory() as root:
            result=build_bundle({'type':'static_web_project','files':[
                {'name':'index.html','content':'<!doctype html><title>Component check</title>'},
                {'name':'core.js','content':'module.exports={add:(a,b)=>a+b};'},
                {'name':'test_core.js','content':"const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const {add}=require('./core.js');test('addition',()=>assert.equal(add(2,3),5));test('home hidden',()=>assert.equal(fs.existsSync('/home/admin-ubuntu'),false));"}
            ]},root,str(uuid.uuid4()))
            self.assertEqual(result['package_qa']['status'],'PACKAGE_TESTS_PASS',result['package_qa'])
