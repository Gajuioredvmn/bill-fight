# 真實時間、真的開聲音跑
import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *; import json
port=serve(); p=sync_playwright().start(); b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS); c=b.new_context(viewport={'width':195,'height':422},device_scale_factor=1,has_touch=True,is_mobile=True); g=c.new_page(); errs=[]
g.on('pageerror',lambda e:(errs.append(str(e)),print('E',str(e)[:500],flush=True))); g.on('console',lambda m: m.type=='error' and print('C',m.text[:200],flush=True)); g.on('response',lambda r:r.status>=400 and print(r.status,r.url))
g.add_init_script("localStorage.setItem('tan-wode-1',%r)"%json.dumps(dict(seen=dict(op=1,tut=1),prog=9,learned=['ade'],load=['ade'])))
g.goto(f'http://127.0.0.1:{port}/dist/index.html'); g.wait_for_selector('#title',timeout=60000); g.mouse.click(100,60); g.wait_for_timeout(1500)
print(g.evaluate("()=>G.V&&[document.querySelectorAll('.scr').length]")); g.tap('#title .a'); g.wait_for_timeout(1500); g.tap('#wall .go'); g.wait_for_timeout(9000)
for i in range(6): g.mouse.click(100,200); g.wait_for_timeout(700)
import time; t=time.time(); n=0
while time.time()-t<float(sys.argv[1]):
    s=g.evaluate("()=>{const f=G.f;if(!f)return null;const a=f.As[0];return {live:G.live,t:+f.time.toFixed(1),bar:+f.bar.toFixed(0),r:f.round,q:document.querySelector('.rep')?1:0,o:f.over,a:a&&!a.fe&&a.ph==='go'?a.type:null,op:f.open(),w:G.V.a.r?.name}}")
    if s:
        if s['q']: g.evaluate("()=>document.querySelector('.rep')?.click()")
        elif s['live']:
            k=s['a'] and dict(L='L',R='R',S='U').get(s['a']) or ('U' if s['op'] in('stun','act') else None)
            if k: dx,dy=dict(L=(-50,0),R=(50,0),U=(0,-50))[k]; g.mouse.move(100,250); g.mouse.down(); g.mouse.move(100+dx,250+dy); g.mouse.up()
        n+=1
        if n%25==0: print(round(time.time()-t),s,flush=True)
    g.wait_for_timeout(60)
g.screenshot(path='/home/claude/w/t/rt.jpg',type='jpeg'); print('錯誤',errs[:5]); b.close(); p.stop()
