# 眼睛近照：ey.py 輸出 → 每人四格（瞇眼、閉眼、單眨、痛）
import sys; sys.path.insert(0,'/home/claude/w/t'); out=sys.argv[1]; who=(sys.argv[2] if len(sys.argv)>2 else 'qi,yi,ade,jiu,lin,hao,bo,ma,nv,kid').split(','); sys.argv=['md','x','y']
import md; from PIL import Image
S=md.S_; F=[dict(squint=1),dict(blinkL=1,blinkR=1),dict(blinkL=1,squint=.3),dict(squint=.7,blinkR=.75,blinkL=.35,browSad=1)]; W,H=420,240; o=Image.new('RGB',(W*4,H*len(who)),md.BG)
for r,w in enumerate(who):
    S.clear(); i=S.put(w)
    for c,f in enumerate(F):
        S.lit(k=[1.16,1.1,1.05],m=[.95,.80,.86],s=[.62,.42,.66]); S.pose(i,act='ready',lean=[0,0,0],head=[0,.15,0],look=[0,0],face='calm',f2=f,**md.dn); ey=S.ev("()=>window.actors[0].at('eyeL',[0,0,0])[1]"); ex=S.ev("()=>(window.actors[0].at('eyeL',[0,0,0])[0])")
        im=S.grab('ey',W*2,H*2,[0,ey,.95],[0,ey,-.3],8.5).resize((W,H),Image.LANCZOS); o.paste(im,(c*W,r*H),im)
o.save(out); S.g.close()
