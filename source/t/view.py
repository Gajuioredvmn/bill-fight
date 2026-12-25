import sys,json; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
# view.py 名字 輸出 [w h] ：臉的特寫一排表情＋半身
n=sys.argv[1]; out=sys.argv[2]; g=Page('t/view.html',560,700); g.wait(); print(g.ev("([n,o])=>show(n,o)",[n,{'d':1.45,'y':-.10}]))
A=[({},{}),({'f':{'smile':1,'squint':.5,'browUp':.3}},{}),({'f':{'open':1,'browUp':1,'wide':1}},{}),({'f':{'browDown':1,'teeth':.9,'open':.35,'sneer':.6,'squint':.4}},{}),({'f':{'browSad':1,'frown':1,'open':.2}},{}),({'ry':.7},{})]
W=Image.new('RGB',(560*3,700*2))
for i,(o,_) in enumerate(A): o={**o,'d':1.45,'y':-.10}; g.ev("o=>pose(o)",o); g.shot('/tmp/_v.png'); W.paste(Image.open('/tmp/_v.png').convert('RGB'),((i%3)*560,(i//3)*700))
W.save(out,quality=88); print(g.errs[:4]); g.close()
