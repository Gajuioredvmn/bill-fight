import sys,io; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/w/fonts/LXGWWenKaiTC-Bold.ttf',26)
class Lab:
    def __init__(s,w=390,h=844,quiet=True): s.g=Page('t/lab.html',w,h,quiet=quiet); s.g.wait(); s.w,s.h=w,h; s.fr=[]
    def ev(s,x,*a): return s.g.ev(x,*a)
    def open(s,i,**o): return s.ev("([i,o])=>open_(i,o)",[i,o])
    def snap(s,label='',crop=None):
        s.ev("draw()"); b=s.g.g.screenshot(type='jpeg',quality=92); im=Image.open(io.BytesIO(b)).convert('RGB')
        if crop: im=im.crop(crop)
        if label: d=ImageDraw.Draw(im); d.text((8,im.height-38),label,font=F,fill='#fff',stroke_width=4,stroke_fill='#000')
        s.fr.append(im)
    def save(s,out,cols=5,sc=1.):
        W,H=s.fr[0].size; W2,H2=int(W*sc),int(H*sc); r=(len(s.fr)+cols-1)//cols; o=Image.new('RGB',(W2*cols,H2*r))
        for i,f in enumerate(s.fr): o.paste(f.resize((W2,H2),Image.LANCZOS) if sc!=1 else f,((i%cols)*W2,(i//cols)*H2))
        o.save(out,quality=88); print(out,o.size,'錯誤',s.g.errs[:4]); s.fr=[]
    def close(s): s.g.close()
