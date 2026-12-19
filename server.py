import os, json, hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from engine import plan
from storage import records, save, query

class Handler(BaseHTTPRequestHandler):
    def send(self, value, status=200):
        html = isinstance(value,bytes)
        self.send_response(status)
        self.send_header('Content-Type',('text/html' if html else 'application/json')+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(value if html else json.dumps(value).encode())

    def authorized(self):
        key = os.getenv('ADMIN_KEY','')
        if key and hmac.compare_digest(key.encode(),self.headers.get('X-Key','').encode()):
            return True
        self.send({'error':'Set ADMIN_KEY on the server and enter the matching key.'},403)
        return False

    def do_GET(self):
        if self.path == '/':
            return self.send(Path('index.html').read_bytes())
        if self.path == '/api/campaigns':
            if self.authorized():
                self.send(records())
            return
        self.send({'error':'Page missing'},404)

    def do_POST(self):
        try:
            size = int(self.headers.get('Content-Length',0))
            if not 0 < size <= 8192 or self.headers.get_content_type() != 'application/json':
                raise ValueError('Check request size and type.')
            data = json.loads(self.rfile.read(size))
            if self.path == '/api/campaigns':
                key = save(plan(data))
                return self.send(records(key)[0],201)
            if self.path == '/api/archive':
                if not self.authorized():
                    return
                if not isinstance(data,dict) or type(data.get('id')) != int or type(data.get('archived')) != bool:
                    raise ValueError('Invalid status request.')
                query('UPDATE campaigns SET archived=? WHERE id=?',(int(data['archived']),data['id']))
                return self.send(records())
            self.send({'error':'Page missing'},404)
        except (ValueError,OverflowError,RecursionError) as e:
            self.send({'error':str(e)[:180]},400)

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','3000'))),Handler).serve_forever()
