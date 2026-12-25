# 人物本體檢查：md.py 人[,人] 輸出前綴 → 每人一張 4x2 大圖（正臉、側臉、張嘴、低頭、轉頭、背面、舉手）
import sys; sys.path.insert(0,'/home/claude/w/art'); from shots import *
A=lambda P,F,N,pose='relax',pole=(1,-.7,0):dict(P=list(P),F=list(F),N=list(N),pose=pose,pole=list(pole),prop=None,o={})
dn=dict(L=A([.20,-.12,-.18],[-.1,-.6,.7],[0,-1,-.2]),R=A([.20,-.12,-.18],[-.1,-.6,.7],[0,-1,-.2]))
up=dict(L=A([.26,.42,-.10],[.1,.95,.1],[0,.0,1],'open'),R=A([.26,.42,-.10],[.1,.95,.1],[0,0,1],'open'))
fw=dict(L=A([.12,.16,.16],[-.2,.4,.9],[0,-1,.3],'open'),R=A([.12,.16,.16],[-.2,.4,.9],[0,-1,.3],'open'))
S_=Sh(); W,H=620,760; BG=(120,150,140)
V=[('front',0,dict(face='calm',**dn),-.03,21),('l34',.75,dict(face='smug',f2=dict(smile=1,teeth=.6),**dn),-.03,21),('laugh',0,dict(face='laugh',f2=dict(open=1,teeth=.9),**dn),-.03,21),('down',-.5,dict(face='calm',head=[.38,0,.12],lean=[.1,0,0],**dn),-.08,28),
('turn',.0,dict(face='shock',head=[-.15,.75,-.1],**dn),-.05,26),('back',2.6,dict(face='calm',**dn),-.10,32),('arms',.35,dict(face='yellhappy',**up),-.10,48),('fwd',-.35,dict(face='happy',head=[.05,-.35,.12],lean=[.28,0,0],**fw),-.14,42)]
import json as _j,base64 as _b,zlib,struct
def eyey(who):
    z=zlib.decompress(_b.b64decode(_j.load(open('/home/claude/w/dist/a/'+who+'.json'))['z'])); n=struct.unpack('<I',z[4:8])[0]; return _j.loads(z[8:8+n])['lm']['eyeL'][1]
def sheet(who,out):
    ey=eyey(who)
    o=Image.new('RGB',(W*4,H*2),BG)
    for n,(nm,yaw,ps,dy,f) in enumerate(V):
        S_.clear(); i=S_.put(who,**(dict(yaw=yaw) if yaw else {})); S_.lit(k=[1.16,1.1,1.05],m=[.95,.80,.86],s=[.62,.42,.66]); S_.pose(i,**dict(act='rest' if 0 else 'ready',lean=ps.get('lean',[0,0,0]),head=ps.get('head',[0,0,0]),look=[0,0],**{k:v for k,v in ps.items() if k not in('lean','head')}))
        ey=S_.ev("()=>window.actors[0].at('eyeL',[0,0,0])[1]")
        im=S_.grab('md_tmp',W,H,[0,ey+dy+.03,.95],[0,ey+dy,-.3],f); o.paste(im,((n%4)*W,(n//4)*H),im if im.mode=='RGBA' else None)
    o.save(out)
if __name__=='__main__':
    for w in sys.argv[1].split(','): sheet(w,f'{sys.argv[2]}_{w}.png'); print(w)
    print(S_.g.errs[:3]); S_.g.close()
