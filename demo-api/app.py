import os, time, secrets, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import json
from urllib.parse import urlsplit
MODE=os.getenv('DEMO_MODE','healthy')
class Handler(BaseHTTPRequestHandler):
 def do_GET(self): self.handle_request()
 def do_POST(self): self.handle_request()
 def handle_request(self):
  path=urlsplit(self.path).path
  if path != '/health': time.sleep({'healthy':.025,'degraded':.35,'optimized':.005}.get(MODE,.025))
  code=200; data={'ok':True}
  if path=='/health': data={'ok':True,'mode':MODE}
  elif path=='/login' and self.command=='POST':
   self.rfile.read(min(int(self.headers.get('Content-Length',0)),4096)); data={'token':'demo-token'}
  elif path=='/products': data={'products':[{'id':1,'name':'Hammer','price':20}]}
  elif path in ('/cart','/checkout','/orders'):
   if self.headers.get('Authorization')!='Bearer demo-token': code=401;data={'ok':False}
   else:
    if self.command=='POST': self.rfile.read(min(int(self.headers.get('Content-Length',0)),4096))
    data={'ok':True,'order':secrets.token_hex(4)}
  else: code=404;data={'ok':False}
  body=json.dumps(data).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
 def log_message(self,*args): pass
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8080),Handler).serve_forever()
