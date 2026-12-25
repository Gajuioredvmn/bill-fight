import sys,json; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
g=Page('t/scene.html',390,844,quiet=False); g.wait()
rest={'L':{'p':[.17,.055,-.08],'F':[-.45,-.12,1],'N':[0,-1,-.1],'pose':'relax','pole':[1,-.5,.1]},'R':{'p':[-.17,.055,-.08],'F':[.45,-.12,1],'N':[0,-1,-.1],'pose':'relax','pole':[-1,-.5,.1]},'mL':{'p':[-.17,.055,.44],'F':[.25,-.08,-1],'N':[0,-1,0],'pose':'relax','pole':[-1,-.4,0]},'mR':{'p':[.17,.055,.44],'F':[-.25,-.08,-1],'N':[0,-1,0],'pose':'relax','pole':[1,-.4,0]}}
SETN=sys.argv[2] if len(sys.argv)>2 else 's1'; WHO=(sys.argv[3] if len(sys.argv)>3 else 'ade').split(',')
P1={**rest,'L':{'p':[.185,.32,-.06],'F':[-.25,.75,.55],'N':[-.2,-.5,.8],'pose':'pinch','pole':[1,-.7,-.3]},'f':{'smile':1,'teeth':.4,'browUp':.6}}
P2={**rest,'R':{'p':[-.05,.10,-.03],'F':[.25,-.4,1],'N':[.1,-1,-.4],'pose':'pinch','pole':[-1,-.1,-.2]},'lean':[.36,0,0],'mR':{'p':[.02,.12,.20],'F':[-.75,.05,-.65],'N':[-.8,-.1,.5],'pose':'open','pole':[1,-.4,.2]},'f':{'open':.8,'browUp':.8,'wide':.5}}
A=[(w,o) for w in WHO for o in (rest,P1,P2)]
print(g.ev("([n,o])=>bg(n,o)",[SETN,{}]))
W=Image.new('RGB',(390*len(A),844))
for i,(n,o) in enumerate(A): print(n,g.ev("([n,o])=>set(n,o)",[n,o])); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),(i*390,0))
W.save(sys.argv[1],quality=88); print(g.errs[:3]); g.close()
