import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
out=sys.argv[1]; N=sys.argv[2:]; g=Page('t/view.html',640,560,quiet=True); g.wait(); W=Image.new('RGB',(640*2,560*((len(N)+1)//2)))
for j,n in enumerate(N): g.ev("([n,o])=>show(n,o)",[n,{'d':.72,'y':-.03,'f':{'open':.7,'smile':.3}}]); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),((j%2)*640,(j//2)*560))
W.save(out,quality=88); g.close()
