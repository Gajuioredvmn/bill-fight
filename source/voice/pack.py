# 收音後製：剪頭尾、等化、壓縮、拉齊音量、一點點空間，打包成每人一檔
import sys,os,json,subprocess,numpy as np,soundfile as sf,scipy.signal as ss
sys.path.insert(0,'/home/claude/w/voice'); from lines import load; from emo import emo,vis
O='/home/claude/vo/out/'; D='/home/claude/w/dist/a/'; SR=32000
SEMI=dict(hao=-1.6,bo=-.8,small=.0); ROOM=dict(nar=(.9,.16),bo=(.5,.08)); LV=dict(nar=-17.5,crowd=-19,kid=-19.5,bo=-18)
def sos(k,f,o=2): return ss.butter(o,f/(SR/2),k,output='sos')
def peak(x,f,g,q=1.): A=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); a0=1+al/A; return ss.lfilter([(1+al*A)/a0,-2*np.cos(w)/a0,(1-al*A)/a0],[1,-2*np.cos(w)/a0,(1-al/A)/a0],x)
def fin(f,q,who):
    w,sr=sf.read(f,dtype='float32'); w=w if w.ndim==1 else w.mean(1); a,b=max(0,int((q['on']-.035)*sr)),min(len(w),int((q['off']+.09)*sr)); w=w[a:b]
    st=SEMI.get(who,0)
    if st: r=2**(st/12); w=ss.resample_poly(w,1000,int(round(1000*r))); 
    from math import gcd; g=gcd(sr,SR); w=ss.resample_poly(w,SR//g,sr//g).astype('f8'); 
    if st: # 音高降了、長度變長，再壓回來
        import librosa; w=librosa.effects.time_stretch(w.astype('f4'),rate=1/2**(st/12)).astype('f8')
    w=ss.sosfilt(sos('high',85),w); w=peak(peak(w,250,-1.5,.9),3200,2.5,.9); e=np.sqrt(np.convolve(w**2,np.ones(int(SR*.03))/int(SR*.03),'same')); act=e>e.max()*.10; rms=np.sqrt((w[act]**2).mean()); w=w*(10**(-20/20)/rms)
    en=ss.lfilter([1-np.exp(-1/(SR*.012))],[1,-np.exp(-1/(SR*.012))],np.abs(w)); th=.11; w=w*np.where(en>th,(th/np.maximum(en,1e-6))**.42,1); act=e>e.max()*.10; rms=np.sqrt((w[act]**2).mean()); w=w*(10**(LV.get(who,-18.5)/20)/rms); 
    if who in ROOM: t,m=ROOM[who]; L=int(t*SR); q_=np.arange(L)/SR; ir=np.random.default_rng(1).normal(0,1,L)*np.exp(-q_*6.9/t); ir=ss.sosfilt(sos('low',4200),ir); ir/=np.sqrt((ir**2).sum()); w=np.concatenate([w,np.zeros(int(L*.7))]); w=w+ss.oaconvolve(w,ir)[:len(w)]*m*2
    n=int(.006*SR); w[:n]*=np.linspace(0,1,n); k=int(.03*SR); w[-k:]*=np.linspace(1,0,k); return np.tanh(w*1.05)/1.05
if __name__=='__main__':
    L=load(); M={}; by={}; miss=0; bad=[]
    for x in L: by.setdefault(x['who'],[]).append(x)
    for who,X in by.items():
        p=.15; out=[np.zeros(int(p*SR))]; M[who]={}
        for x in X:
            f=O+x['id']+'.json'; d=json.load(open(f)) if os.path.exists(f) else None; T=[q for q in (d or {}).get('takes',[]) if os.path.exists(O+q['f'])] if d and d['text']==x['text'] else []
            if not T: miss+=1; continue
            q=min(T,key=lambda z:z['s']); 
            if q['s']>2.4: bad.append((x['id'],q['s'],x['text'],q['h']))
            w=fin(O+q['f'],q,who); M[who].setdefault(x['key'],[]).append([round(p,3),round(len(w)/SR,3),x['text'].strip(),emo(x),vis(x['text'])]); g=np.zeros(int(.16*SR)); out+=[w,g]; p+=(len(w)+len(g))/SR
        for x in X:
            if x['key'] not in M[who]: M[who][x['key']]=[]
            if not M[who][x['key']] or M[who][x['key']][0][0]<0: M[who][x['key']].append([-1,round(max(.8,len(x['text'])*.2),2),x['text'].strip(),emo(x),vis(x['text'])])
        if len(out)>1: y=np.concatenate(out); sf.write('/tmp/v.wav',y.astype('f4'),SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/v.wav','-ac','1','-ar','32000','-b:a','48k',D+'v_%s.mp3'%who],check=True)
        elif os.path.exists(D+'v_%s.mp3'%who): os.remove(D+'v_%s.mp3'%who)
        print(who,len(out)//2,'/',len(X),'句',round(p),'秒',os.path.getsize(D+'v_%s.mp3'%who)//1024 if os.path.exists(D+'v_%s.mp3'%who) else 0,'KB')
    M['sfx']=json.load(open('/home/claude/w/snd/sfx.json')); M['music']=json.load(open('/home/claude/w/snd/music.json')); json.dump(M,open(D+'voice.json','w'),ensure_ascii=False,separators=(',',':')); print('還缺',miss,'句；要重錄',bad[:20])
