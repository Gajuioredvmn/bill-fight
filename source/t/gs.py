# 拿法檢查圖：gs.py 人 輸出 → 每樣東西兩個角度，並用真實外形量插多深
import sys; sys.path.insert(0,'/home/claude/w/t'); W_=sys.argv[1].split(','); out=sys.argv[2]; sys.argv=['md','x','y']
import md,pen,numpy as np; from PIL import Image,ImageDraw
S=md.S_; A=md.A; PN='phoneS,calc,stackB,empty,wallet,env,cashB,hanky,purse,mug,cupM,wine,tea,sake'.split(',')
for who in W_:
    o=Image.new('RGB',(14*170,3*230),md.BG); R=[]
    for c,pn in enumerate(PN):
        for r,(F,N) in enumerate((([-.05,.95,.25],[-.2,-.1,1]),([-.3,.35,.9],[-.2,-1,.3]),([-.9,.2,.4],[-.35,-.05,-.9]))):
            if pn in('mug','cupM','wine','tea','sake') and r<2: F,N=(([-.75,.05,.6],[-.6,-.0,-.8]),([-.73,.37,.56],[-.55,-.05,-.8]))[r]
            S.clear(); i=S.put(who); S.lit(k=[1.16,1.1,1.05],m=[.95,.80,.86],s=[.62,.42,.66]); a=dict(A([.20,.20,.06],F,N,'wrap'),prop=pn); S.pose(i,act='ready',lean=[0,0,0],head=[0,-.5,0],look=[0,0],face='calm',L=a,R=md.dn['R'])
            if r==0:
                S.ev("()=>{window.T_={G:{V:{a:window.actors[0],m:null}},St:window.St};window.__sent={}}"); Q=pen.parts(S.ev(pen.DUMP)); k=[x for x in Q if '手上L' in x]; P,F_=Q[k[0]]; H=Q['他手L']; d1=pen.inside(P,*H); d2=pen.inside(H[0],P,F_); R.append((pn,round(max(d1.max(),d2.max())*1000,1)))
            ct=S.ev("()=>{const p=window.actors[0].h.L.prop.position,w=window.actors[0].h.L.P;return [(p.x+w.x)/2,(p.y+w.y)/2+.02,(p.z+w.z)/2]}"); im=S.grab('gs',510,690,[ct[0]-.05,ct[1]+.10,.95],ct,19).resize((170,230),Image.LANCZOS); o.paste(im,(c*170,r*230),im)
    o.save(f'{out}_{who}.png'); print(who,R)
S.g.close()
