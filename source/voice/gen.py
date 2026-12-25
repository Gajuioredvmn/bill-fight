# 逐句錄音：gen.py [誰,誰] ；不清楚的自動重錄，留最好的一次
import sys,os,json,time,re; sys.path.insert(0,'/home/claude/w/voice'); import numpy as np,soundfile as sf,vt
from lines import load
O='/home/claude/vo/out/'; C='/home/claude/vo/cast/'; os.makedirs(O,exist_ok=True)
REF={'me2':'me'}; NOREF=('crowd',)
def ref(x):
    w=x['who']; 
    if w=='ending': return C+x['key']+'.wav'
    if w in NOREF: return None
    return C+REF.get(w,w)+'.wav'
CPS=dict(nar=3.6,bo=2.4,ma=3.4,hao=4.2,lin=4.4,qi=5.6)
def judge(x,w,sr):
    m=vt.meas(w,sr); t=x['text']; n=max(1,len(re.sub(r'[^\u4e00-\u9fff]','',t))); h=vt.hear(w,sr); p=vt.per(t,h[0]) if n>1 else 0; sp=max(.08,m['off']-m['on']); c=n/sp; g=CPS.get(x['who'],5.); s=p*6+max(0,abs(np.log(c/g))-.45)*1.5+(1.2 if (len(w)/sr-m['off'])<.02 else 0)+(1 if m['peak']<.03 else 0)
    return dict(s=round(float(s),2),per=round(p,2),h=h[0],em=h[1],cps=round(float(c),1),f0=m['f0'],hi=m['hi'],dur=round(len(w)/sr,2),on=float(m['on']),off=float(m['off']))
def rec(x,tries=3,first=1):
    f=O+x['id']+'.json'; d=json.load(open(f)) if os.path.exists(f) else dict(text=x['text'],style=x['style'],takes=[])
    if d['text']!=x['text'] or d['style']!=x['style']: d=dict(text=x['text'],style=x['style'],takes=[])
    n=len(re.sub(r'[^\u4e00-\u9fff]','',x['text'])); st=x['style']; st=(st+'，' if st else '')+'咬字清楚'
    for k in range(tries):
        sd=first+k
        if any(q['seed']==sd for q in d['takes']): continue
        if d['takes'] and min(q['s'] for q in d['takes'])<=(.9 if n>3 else 1.3): break
        w,sr=vt.say(vt.spoken('('+st+')'+x['text']),ref=ref(x),seed=sd,n=int(max(15,n*(2.9 if x['who'] in('nar','bo','ma') else 2.4)+12)),flow_steps=7); q=judge(x,w,sr); q['seed']=sd; q['f']=f"{x['id']}_{sd}.wav"; sf.write(O+q['f'],w,sr,subtype='PCM_16'); d['takes'].append(q); json.dump(d,open(f,'w'),ensure_ascii=False)
    return min(d['takes'],key=lambda q:q['s'])
if __name__=='__main__':
    L=load(); who=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else None; tries=int(sys.argv[2]) if len(sys.argv)>2 else 3
    if who: L=sorted([x for x in L if x['who'] in who],key=lambda x:who.index(x['who']))
    L=sorted(L,key=lambda x:(min(x['i'],3),0 if x['who'] in('nar','ending') else 1))
    T=time.time()
    for i,x in enumerate(L):
        t=time.time(); q=rec(x,tries); print(f"{i+1}/{len(L)} {x['id']} {x['text'][:16]} → {q['h'][:16]} s{q['s']} {q['dur']}s {time.time()-t:.0f}s 共{(time.time()-T)/60:.0f}分",flush=True)
    print('完成',flush=True)
