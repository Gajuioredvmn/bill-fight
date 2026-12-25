# 用遊戲裡的人物拍去背照：看板、頭像、拳頭、道具圖示
import sys,base64,io,json; sys.path.insert(0,'/home/claude/w/t'); from pw import *; from PIL import Image
OUT='/home/claude/w/art/out/shot/'; os.makedirs(OUT,exist_ok=True)
class Sh:
    def __init__(s): s.g=Page('t/lab.html',400,400,quiet=False); s.g.wait(); s.ev("open_(0)")
    def ev(s,x,*a): return s.g.ev(x,*a)
    def clear(s): s.ev("clear_()")
    def put(self_,i,**o): return self_.ev("([i,o])=>put_(i,o)",[i,o])
    def pose(self_,k,**o): return self_.ev("([k,o])=>pose_(k,o)",[k,o])
    def lit(self_,**o): return self_.ev("o=>lit(o)",o)
    def add(s,n,p,r=None,k=1): return s.ev("([n,p,r,k])=>addp(n,p,r,k)",[n,p,r,k])
    def grab(s,name,w,h,p,l,f,roll=0):
        d=s.ev("([w,h,o])=>grab(w,h,o)",[w,h,dict(p=p,l=l,f=f,roll=roll)]); im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))); im.save(OUT+name+'.png'); return im
