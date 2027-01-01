import http.server,re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dist')
H=dict(re.findall(r'^\s+([A-Z][\w-]+): (.*)$',open(D+'/_headers').read(),re.M))
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def end_headers(s):
        [s.send_header(k,v) for k,v in H.items()]; super().end_headers()
    def send_error(s,code,message=None,explain=None):  # jako Netlify: neznámá adresa dostane 404.html
        if code!=404: return super().send_error(code,message,explain)
        b=open(D+'/404.html','rb').read(); s.send_response(404); s.send_header('Content-Type','text/html; charset=utf-8'); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_POST(s):  # napodobení Netlify: o děkovné stránce rozhoduje jméno formuláře, ne action v odeslané stránce
        import glob,re
        from urllib.parse import parse_qs
        d=s.rfile.read(int(s.headers.get('Content-Length',0))); open('/tmp/odeslano.txt','ab').write(d+b'\n')
        akce={}
        for f in sorted(glob.glob(D+'/**/*.html',recursive=True)):
            for n,x in re.findall(r'<form name="([^"]+)"[^>]*action="([^"]+)"',open(f).read()): akce.setdefault(n,x)
        s.send_response(303); s.send_header('Location',akce.get(parse_qs(d.decode()).get('form-name',[''])[0],'/404.html')); s.send_header('Content-Length','0'); s.end_headers()
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8124),S).serve_forever()
