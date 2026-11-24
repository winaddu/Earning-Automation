from http.client import HTTPConnection
from pathlib import Path
import tempfile
import threading
import unittest
from my_agent.preview import make_preview

class ProductPreviewTests(unittest.TestCase):
    def test_preview_does_not_expose_files_or_accept_uploads(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/'index.html').write_text('<title>Offline product</title>');(root/'private.txt').write_text('not exposed')
            server=make_preview(root);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                def request(path,method='GET',host=None):
                    c=HTTPConnection('127.0.0.1',server.server_port,timeout=3);c.request(method,path,headers={'Host':host or f'127.0.0.1:{server.server_port}'})
                    r=c.getresponse();answer=(r.status,r.read(),dict(r.getheaders()));c.close();return answer
                code,_,headers=request('/');self.assertEqual(code,200);self.assertIn("connect-src 'none'",headers['Content-Security-Policy'])
                self.assertEqual(request('/private.txt')[0],404);self.assertEqual(request('/../private.txt')[0],404)
                self.assertEqual(request('/',host='evil.invalid')[0],403);self.assertEqual(request('/','POST')[0],501)
            finally:server.shutdown();server.server_close();thread.join()
