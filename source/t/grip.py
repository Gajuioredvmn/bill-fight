# 算每個人拿每樣東西的手勢 → src/grip.json
import sys,json,math; who=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else 'ade,qi,yi,jiu,lin,hao,bo,ma,nv,kid,small,me,mef'.split(','); only=sys.argv[2].split(',') if len(sys.argv)>2 else None; sys.argv=['md','x','y']
sys.path.insert(0,'/home/claude/w/t'); import md
S=md.S_; b=lambda u,w,v,hu,hw,hv,r=0:dict(u=u,w=w,v=v,hu=hu,hw=hw,hv=hv,r=math.radians(r))
SPEC=dict(
 phone=dict(box=[b(0,0,0,.076,.038,.0056)],want=.75),
 calc=dict(box=[b(0,0,.002,.0725,.0475,.0112)],want=.75),
 stackB=dict(box=[b(0,0,0,.040,.088,.0166)],want=.9),
 empty=dict(box=[b(0,.030,0,.0425,.029,.0052,22),b(0,-.030,0,.0425,.029,.0052,-22)],want=.75),
 wallet=dict(box=[b(.002,0,.001,.052,.0575,.0095)],want=.75),
 env=dict(box=[b(0,0,0,.069,.044,.0055)],want=1.0),
 cashB=dict(box=[b(u*.088,0,-.0176*(u*u-.33),.0185,.040,.0045) for u in(-.8,-.4,0,.4,.8)],want=1.15,xb=[.75,.9,1.05,1.2,1.35]),
 hanky=dict(box=[b(0,0,0,.045,.050,.022)],want=.75),
 purse=dict(box=[b(0,0,0,.046,.060,.030)],want=.75),
 mug=dict(r=.0355),cupM=dict(r=.0405),wine=dict(r=.0375),tea=dict(r=.029),sake=dict(r=.027))
OUT='/tmp/grip_%s.json'%'_'.join(who); G={}
for w in who:
    S.clear(); S.ev("()=>{window.mines=[]}"); mine=w in('me','mef'); i=S.ev("o=>mine_(o)",dict(chr=w)) if mine else S.put(w)
    if not mine: S.pose(i,act='ready',L=md.A([.2,.2,.05],[0,1,.1],[0,0,1],'open'),R=md.dn['R'])
    for n,sp in SPEC.items():
        if only and n not in only: continue
        r=S.ev("([i,s,k])=>fitGrip(i,s,k)",[i,sp,'mines' if mine else 'actors']); G.setdefault(w,{})[n]=r['g']; print(w,n,'縫',r['gap'],'插',r['pen'],'分',r['cost'],r['g']['f'][0],r['g']['to'],r['g']['ts'],r['g']['x'],r['g']['y'],r['g'].get('z',0),flush=True)
json.dump(G,open(OUT,'w'),separators=(',',':')); S.g.close(); print(os.path.getsize(OUT) if 0 else 'ok')
