"""Loopback-only static product preview; no uploads, secrets, APIs or telemetry."""
import argparse
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path


def make_preview(directory,port=0):
    directory=Path(directory).resolve()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            if self.headers.get('Host') not in (f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'):
                self.send_error(403);return
            name='index.html' if self.path=='/' else self.path.removeprefix('/')
            if name not in ('index.html','style.css','core.js','ui.js','sample.csv'):
                self.send_error(404);return
            path=directory/name
            if path.is_symlink() or not path.is_file():self.send_error(404);return
            content=path.read_bytes()
            mime={'.html':'text/html','.css':'text/css','.js':'text/javascript','.csv':'text/csv'}[path.suffix]
            self.send_response(200);self.send_header('Content-Type',mime+'; charset=utf-8');self.send_header('Content-Length',str(len(content)))
            self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer')
            self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'self'; style-src 'self'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
            self.end_headers();self.wfile.write(content)
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);parser.add_argument('--port',type=int,default=8781)
    args=parser.parse_args();server=make_preview(args.directory,args.port)
    print(f'Product preview: http://127.0.0.1:{server.server_port}',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
