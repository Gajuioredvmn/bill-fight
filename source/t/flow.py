import sys,io; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/w/fonts/LXGWWenKaiTC-Bold.ttf',24)
class Flow:
    def __init__(s,w=390,h=844,aa=0,save=None,quiet=False):
        s.port=serve(); s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS); s.c=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=True,is_mobile=True); s.g=s.c.new_page(); s.errs=[]; s.w,s.h=w,h; s.fr=[]
        def con(m):
            t=m.text
            if 'GL Driver' in t or 'GPU stall' in t: return
            if m.type in('error','warning'): s.errs.append(t); 
            if not quiet and '404' not in t: print('C',t[:300],flush=True)
        s.g.on('console',con); s.g.on('pageerror',lambda e:(s.errs.append(str(e)),print('E',str(e)[:900],flush=True)))
        s.g.on('response',lambda r: r.status>=400 and print('404',r.url.split('/')[-1],flush=True))
        s.g.add_init_script("window.__shot=1;window.__aa=%d;"%aa+("localStorage.setItem('tan-wode-1',%r);"%save if save else ''))
        s.g.goto(f'http://127.0.0.1:{s.port}/dist/index.html'); s.g.wait_for_function("document.querySelector('#title')",timeout=120000)
    def ev(s,x,*a): return s.g.evaluate(x,*a)
    def run(s,t,dt=1/30):
        """不畫圖，快轉"""
        n=max(1,round(t/dt))
        while n>0: k=min(n,10); s.ev("async([k,d])=>{window.__nr=1;for(let i=0;i<k;i++){T_.frame(d);await 0}window.__nr=0;await new Promise(r=>setTimeout(r,0))}",[k,dt]); n-=k
    def snap(s,label=''):
        s.ev("()=>{T_.frame(1/60)}"); s.g.wait_for_timeout(60); im=Image.open(io.BytesIO(s.g.screenshot(type='jpeg',quality=92))).convert('RGB')
        if label: d=ImageDraw.Draw(im); d.text((6,im.height-32),label,font=F,fill='#fff',stroke_width=4,stroke_fill='#000')
        s.fr.append(im)
    def tap(s,sel): s.g.dispatch_event(sel,'click')
    def save(s,out,cols=6,sc=.8):
        W,H=s.fr[0].size; W2,H2=int(W*sc),int(H*sc); r=(len(s.fr)+cols-1)//cols; o=Image.new('RGB',(W2*cols,H2*r))
        for i,f in enumerate(s.fr): o.paste(f.resize((W2,H2),Image.LANCZOS),((i%cols)*W2,(i//cols)*H2))
        o.save(out,quality=88); print(out,o.size,'錯誤',[e for e in s.errs if '404' not in e][:4]); s.fr=[]
    def close(s): s.b.close(); s.p.stop()
