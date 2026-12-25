import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
g=Page('t/hands.html',560,480,quiet=True); g.wait(); W=Image.new('RGB',(560*3,480))
for i,v in enumerate([[.5,.35,.35],[-.45,.25,.45],[.1,-.1,.75]]): print(g.ev("([n,v])=>show(n,v)",[sys.argv[2] if len(sys.argv)>2 else 'me',v]) if i==0 else ''); g.ev("([n,v])=>show(n,v)",[sys.argv[2] if len(sys.argv)>2 else 'me',v]); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),(i*560,0))
W.save(sys.argv[1],quality=88); print(g.errs[:3]); g.close()
