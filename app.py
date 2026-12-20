import json, sqlite3, secrets, re
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from engine import simulate
ROOT=Path(__file__).parent
DB=ROOT/'studio.sqlite3'
def connect():
    db=sqlite3.connect(DB); db.execute('CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, session TEXT, result TEXT)'); return db
class Handler(BaseHTTPRequestHandler):
    def send(self,status,body,kind='application/json',cookie=None):
        if not isinstance(body,bytes): body=json.dumps(body).encode()
        self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Content-Security-Policy',"default-src 'self'; frame-ancestors 'none'")
        if cookie: self.send_header('Set-Cookie',f'session={cookie}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers(); self.wfile.write(body)
    def session(self):
        m=re.search(r'(?:^|;\s*)session=([a-f0-9]{64})(?:;|$)',self.headers.get('Cookie','')); return m.group(1) if m else None
    def do_GET(self):
        files={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css')}
        if self.path in files:
            name,kind=files[self.path]; self.send(200,(ROOT/'static'/name).read_bytes(),kind,self.session() or secrets.token_hex(32)); return
        if self.path=='/api/history':
            with connect() as db: rows=db.execute('SELECT id,result FROM runs WHERE session=? ORDER BY id DESC LIMIT 30',(self.session(),)).fetchall()
            self.send(200,[{'id':i,'result':json.loads(r)} for i,r in rows]); return
        self.send(404,{'error':'Not found'})
    def do_POST(self):
        if self.path!='/api/run': self.send(404,{'error':'Not found'}); return
        if self.headers.get('Origin') not in (None,'http://'+self.headers.get('Host','')) or not self.session(): self.send(403,{'error':'Session or origin rejected'}); return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=262144: raise ValueError('Invalid request size')
            result=simulate(json.loads(self.rfile.read(n)))
            with connect() as db: db.execute('INSERT INTO runs(session,result) VALUES(?,?)',(self.session(),json.dumps(result)))
            self.send(200,result)
        except (ValueError,TypeError): self.send(400,{'error':'Invalid simulation input'})
# Extend the established server with an isolated experiment workbench.
from study.http import attach
from study_modes import MODES as STUDY_MODES
import os as _study_os

Handler = attach(Handler, STUDY_MODES, ROOT,
                 Path(_study_os.environ.get('STUDY_DB', str(ROOT / 'studies.sqlite3'))))

if __name__=='__main__':
    print('Open http://127.0.0.1:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
