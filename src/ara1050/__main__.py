import json,sys
from http.server import BaseHTTPRequestHandler,HTTPServer
from . import VERSION,PORT,DEMO,PAGE_HTML,monitor,grafico_svg
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _json(self,v,code=200):
        b=json.dumps(v).encode(); self.send_response(code); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/health": self._json({"ok":True,"agente":"ara1050","porta":PORT})
        elif self.path=="/api/demo": self._json(monitor(DEMO))
        else:
            b=PAGE_HTML.encode(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        if self.path not in ("/api/monitor","/api/monitorar"): self._json({"error":"not found"},404); return
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self._json(monitor(data))
        except Exception as e: self._json({"error":str(e)},400)
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv); args=[]; i=0
    while i<len(argv):
        if argv[i]=="--lang": i+=2; continue
        args.append(argv[i]); i+=1
    cmd=args[0] if args else "demo"
    if cmd in ("--version","version"): print("ara1050",VERSION)
    elif cmd=="demo": print(json.dumps(monitor(DEMO),indent=2,ensure_ascii=False))
    elif cmd in ("monitorar","monitor"):
        if len(args)<2: print("usage: monitorar exemplo/entrada.json",file=sys.stderr); return 2
        with open(args[1],encoding="utf-8") as f: print(json.dumps(monitor(json.load(f)),indent=2,ensure_ascii=False))
    elif cmd=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"
        with open(out,"w",encoding="utf-8") as f: f.write(grafico_svg())
        print("wrote",out)
    elif cmd=="serve":
        print("ARA 1050 at http://127.0.0.1:10500"); HTTPServer(("127.0.0.1",PORT),H).serve_forever()
    else: print("usage: demo | monitorar <file> | grafico [path] | serve | --version [--lang en|pt|es]",file=sys.stderr); return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
