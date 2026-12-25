# 靜態掃：人 × 東西 × 手勢，東西沿掌心方向移動，看插多深（公釐）
import sys; sys.path.insert(0,'/home/claude/w/t'); A_=sys.argv[1:]; sys.argv=['md','x','y']
import md,pen,numpy as np
S=md.S_; A=md.A
def test(who,pn,pose,offs):
    S.clear(); i=S.put(who); a=dict(A([.20,.20,.05],[-.05,.95,.25],[-.2,-.1,1],pose),prop=pn); S.pose(i,act='ready',lean=[0,0,0],head=[0,0,0],look=[0,0],face='calm',L=a,R=A([.25,-.12,-.18],[-.1,-.6,.7],[0,-1,-.2]))
    S.ev("()=>{window.T_={G:{V:{a:window.actors[0],m:null}},St:window.St};window.__sent={}}"); D=S.ev(pen.DUMP); Q=pen.parts(D); k=[x for x in Q if '手上L' in x]
    if not k: return None
    P,F=Q[k[0]]; H=Q['他手L']; N=np.array(S.ev("()=>{const h=window.actors[0].h.L;return [h.N.x,h.N.y,h.N.z]}")); N/=np.linalg.norm(N); r=[]
    for o in offs: d1=pen.inside(P+N*o,*H); d2=pen.inside(H[0],P+N*o,F); r.append(round(max(d1.max(),d2.max())*1000,1))
    return r
if __name__=='__main__':
    offs=np.arange(-.016,.041,.004); print('位移',[int(o*1000) for o in offs])
    for x in A_: who,pn,ps=x.split(':'); print(x,test(who,pn,ps,offs))
    S.S_ if 0 else S.g.close()
