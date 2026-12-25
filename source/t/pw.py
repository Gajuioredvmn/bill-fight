# 共用：開網頁測試（軟體繪圖）
import http.server,threading,os,sys,functools,mimetypes
from playwright.sync_api import sync_playwright
ROOT='/home/claude/w'; TEX='/home/claude/mh/npm/ara3d-data/package/assets/textures'
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self,p):
        p=p.split('?')[0]
        if p.startswith('/tex/'): return TEX+p[4:]
        return ROOT+p
    def log_message(self,*a): pass
    def end_headers(self): self.send_header('Cache-Control','no-store'); super().end_headers()
mimetypes.add_type('text/javascript','.js')
def serve(port=0):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',port),H); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_address[1]
ARGS=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required','--disable-gpu-vsync','--no-proxy-server']
class Page:
    def __init__(s,path,w=390,h=844,dpr=1,quiet=False,touch=False):
        s.port=serve(); s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
        s.c=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=touch,is_mobile=touch); s.g=s.c.new_page(); s.errs=[]
        def con(m):
            t=m.text
            if 'GL Driver Message' in t or 'GPU stall' in t: return
            if m.type in('error','warning'): s.errs.append(t)
            if not quiet: print('C',t[:300],flush=True)
        s.g.on('console',con); s.g.on('pageerror',lambda e:(s.errs.append(str(e)),print('E',str(e)[:600],flush=True)))
        s.g.goto(f'http://127.0.0.1:{s.port}/{path}')
    def ev(s,x,*a): return s.g.evaluate(x,*a)
    def wait(s,x='window.ready',t=120000): s.g.wait_for_function(x,timeout=t)
    def shot(s,f,q=88): s.g.screenshot(path=f,type='jpeg' if f.endswith('jpg') else 'png',**({'quality':q} if f.endswith('jpg') else {}),timeout=120000)
    def close(s): s.b.close(); s.p.stop()
