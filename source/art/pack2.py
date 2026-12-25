from uiart import *
import glob
SH='/home/claude/w/art/out/shot/'; I={}
def load(f,mx,crop=True):
    im=Image.open(f).convert('RGBA'); 
    if crop: b=im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); im=im.crop(b)
    s=mx/max(im.size); im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS) if s<1 else im; return np.asarray(im).copy()
for f in sorted(glob.glob(SH+'h_*.png')): I[os.path.basename(f)[:-4]]=load(f,230)
for f in sorted(glob.glob(SH+'i_*.png')): I[os.path.basename(f)[:-4]]=load(f,150)
for f in sorted(glob.glob(SH+'f_*.png')): 
    im=Image.open(f).convert('RGBA'); w,h=im.size; me='f_me' in f; b=im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); im=im.crop((b[0],b[1],min(w,b[0]+300),h)) if not me else im.crop((max(0,b[2]-300),b[1],b[2],h)); im=im.resize((210,int(im.height*210/im.width)),Image.LANCZOS); a=np.asarray(im).copy(); I[os.path.basename(f)[:-4]]=a
s,pos=pack(I,1536); Image.fromarray(s).save('/home/claude/w/dist/a/ic.webp',quality=88,method=6); json.dump(dict(size=[s.shape[1],s.shape[0]],p=pos),open('/home/claude/w/src/ic.json','w')); fx=json.load(open('/home/claude/w/src/fx.json')); print(s.shape,os.path.getsize('/home/claude/w/dist/a/ic.webp')//1024,'KB')
