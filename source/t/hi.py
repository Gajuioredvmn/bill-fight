# 用手機解析度拍開場：hi.py 人 輸出
from pw import *; from PIL import Image; import io,json
i=int(sys.argv[1]); out=sys.argv[2]
port=serve(); p=sync_playwright().start(); b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS); c=b.new_context(viewport={'width':412,'height':762},device_scale_factor=2.62); g=c.new_page(); g.on('pageerror',lambda e:print('E',str(e)[:300]))
g.add_init_script("window.__shot=1;window.__aa=1;localStorage.setItem('tan-wode-1',%r)"%json.dumps(dict(prog=9,end=1,seen=dict(op=1)))); g.goto(f'http://127.0.0.1:{port}/dist/index.html'); g.wait_for_function("document.querySelector('#title')",timeout=120000); g.wait_for_timeout(300)
g.evaluate("(i)=>{document.querySelector('#title')?.remove();T_.playStage(i)}",i); g.wait_for_timeout(2000); n=0; seen=''
def run(t):
    k=round(t*60)
    while k>0: m=min(k,10); g.evaluate("async k=>{window.__nr=1;for(let i=0;i<k;i++){T_.frame(1/60);await 0}window.__nr=0;await new Promise(r=>setTimeout(r,0))}",m); k-=m
S=[]
for t in range(40):
    run(.3); s=g.evaluate("()=>document.querySelector('.pst')?'P':document.querySelector('#cine .ln')?.textContent||''")
    if s and s!=seen:
        run(.5); seen=s; g.evaluate("()=>T_.frame(1/60)"); g.wait_for_timeout(250); S.append(Image.open(io.BytesIO(g.screenshot(type='png'))).convert('RGB'))
        if s=='P': break
for k,im in enumerate(S): im.save(f'{out}_{k}.png')
print(i,[x.size for x in S]); b.close(); p.stop()
