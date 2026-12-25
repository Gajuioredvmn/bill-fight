import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
# trio.py 輸出 名字… ：每人三格（平常、笑、大叫/生氣）
out=sys.argv[1]; N=sys.argv[2:]; g=Page('t/view.html',420,560,quiet=True); g.wait(); A=[{},{'f':{'smile':1,'squint':.4,'browUp':.5,'teeth':.35}},{'f':{'open':1,'browDown':.8,'teeth':.4,'wide':.6}},{'ry':-.75}]
W=Image.new('RGB',(420*4,560*len(N)))
for j,n in enumerate(N):
    q=g.ev("([n,o])=>show(n,o)",[n,{'d':1.45,'y':-.10}])
    for i,o in enumerate(A): g.ev("o=>pose(o)",{**o,'d':1.45,'y':-.10}); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),(i*420,j*560))
W.save(out,quality=86); print([e for e in g.errs if '404' not in e][:4]); g.close()
