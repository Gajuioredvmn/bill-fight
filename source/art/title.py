# 標題主視覺（直的、橫的）
import posters as po; from posters import *
import sys
def run(name,w,h,shot,mk):
    po.W,po.H=w,h; globals()['W'],globals()['H']=w,h
    a=np.asarray(Image.open(SH+shot+'.png').convert('RGBA')).astype('f4')/255; im=po.grad('#f2a22a','#c4281c',3); im=mk['bg'](im); al=a[...,3:]; g=cv2.GaussianBlur(al[...,0],(0,0),22)[...,None]; im=im*(1-g*.6)+F('#ffd98a')*g*.6; s=cv2.GaussianBlur(np.roll(al[...,0],(16,-10),(0,1)),(0,0),10)[...,None]*.45; im=im*(1-s)+F('#1a0812')*s; im=im*(1-al)+a[...,:3]*al; im=po.oilf(im,3); im=mk['ti'](im); b=paint.brush_noise(w,h,9,34,7,4200,.7)[...,None]; im=np.clip(im*(1+(b-.5)*.14),0,1); y,x=np.mgrid[0:h,0:w].astype('f4'); v=np.clip((np.hypot((x-w/2)/w*1.5,(y-h*.45)/h*1.25)-.55)*1.5,0,.62)[...,None]; im=im*(1-v)+im*F('#5a1420')*v
    Image.fromarray((np.clip(im,0,1)*255+.5).astype('u1')).save('/home/claude/w/dist/a/%s.webp'%name,quality=84,method=6); print(name,os.path.getsize('/home/claude/w/dist/a/%s.webp'%name)//1024,'KB')
def bgv(im): im=po.rays(im,540,1080,30,'#ffd766',.85,0,.5); return po.disc_(im,540,1040,440,'#fff0b8','#ffc85a',4)
def tiv(im): im=po.title(im,[('這攤',330,250,235,0)],cs=('#ffffff','#ffe9a8'),skew=-.05,depth=14); return po.title(im,[('我的！',590,500,312,0)],cs=('#ffe94a','#ff8a1c'),skew=-.05,depth=18)
def bgh(im): im=po.rays(im,1050,470,30,'#ffd766',.85,0,.5); return po.disc_(im,1050,450,360,'#fff0b8','#ffc85a',4)
def tih(im): im=po.title(im,[('這攤',250,170,190,0)],cs=('#ffffff','#ffe9a8'),skew=-.05,depth=12); return po.title(im,[('我的！',360,385,245,0)],cs=('#ffe94a','#ff8a1c'),skew=-.05,depth=14)
if __name__=='__main__':
  run('ti',1080,2340,'group',dict(bg=bgv,ti=tiv))
  if len(sys.argv)<2: run('tiw',1600,900,'groupw',dict(bg=bgh,ti=tih))
