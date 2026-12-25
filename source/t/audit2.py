from audit import *
SPN={0:'lace',1:'selfie',2:'toilet',3:'drink,hug',4:'calc,cut',5:'spin',6:'toast',7:'hanky,cry',8:'dish'}
TY='L R S G W I E D H'.split()
def sample(L,name,dur,acts=(),dt=.08):
    w={}; t=0; acts=list(acts)
    while t<dur:
        L.ev("t=>step(t,1/60)",dt); t+=dt
        while acts and t>=acts[0][0]: L.ev(acts.pop(0)[1])
        for me in(0,1):
            r=L.ev("m=>aud(m)",me)
            for k in('body','arm','prop'):
                if r[k]>(3 if k!='body' else 2) and r[k]>w.get((me,k),(0,))[0]: w[(me,k)]=(r[k],round(t,2),r.get('aa') if k=='arm' else r['at'] if k=='prop' else '')
    for (me,k),v in w.items(): print(name,'我' if me else '他',k,*v,flush=True)
if __name__=='__main__':
    L=Lab(quiet=True); L.ev(JS); L.ev(AUD); ids=[int(x) for x in sys.argv[1].split(',')]
    for i in ids:
        L.open(i); L.ev("hmap()"); id=L.ev("V.d.id")
        RS="()=>{const f=window.f;f.fx={};f.over=null;f.pause=null;f.bar=50;V.mono=0;V.ultN=0;f.hold.on=false;f.dishes=0;V.m.stop();V.m.mode='rest';V.hs=0;V.a.over=null;FXM.clearFx();state('ready',{});step(1.0,1/30)}"
        for ty in TY:
            if ty=='E' and id!='yi': pass
            for sd in(('L','R') if ty in 'SGWE' else ('L',)):
                L.ev(RS); L.ev("([t,s])=>atk(t,s,{wind:.6,go:.45})",[ty,sd])
                L_=dict(L='L',R='R',S='U',G='D',E='D',I='L',D='L').get(ty)
                sample(L,f'{id} {ty}{sd}',1.7,[(.95,"()=>f.holdOn()" if ty in 'HW' else f"()=>f.act('{L_}')")])
        L.ev(RS); sample(L,f'{id} 我付',.6,[(.02,"()=>f.act('U')")])
        for n in SPN[i].split(','):
            L.ev(RS); L.ev("n=>f.special(n)",n); sample(L,f'{id} {n}',5.5,[],.12)
    print('err',L.g.errs[:3]); L.close()
