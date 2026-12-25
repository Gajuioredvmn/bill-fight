import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
src=open('/home/claude/w/t/scene.py').read(); a=src.index("rest={"); b=src.index("SETN="); exec(src[a:b])
g=Page('t/scene.html',390,844,quiet=True); g.wait(); J=[q.split(':') for q in sys.argv[2:]]; W=Image.new('RGB',(390*len(J),844))
for i,(n,w) in enumerate(J): g.ev("([n,o])=>bg(n,o)",[n,{}]); g.ev("([n,o])=>set(n,o)",[w,{**rest,'fov':60,'cam':[0,.50,.90],'at':[0,.17,-.2]}]); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),(i*390,0))
W.save(sys.argv[1],quality=88); print([e for e in g.errs if '404' not in e][:2]); g.close()
