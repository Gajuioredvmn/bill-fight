import json,sys,numpy as np,soundfile as sf
R='/home/claude/vo/ref3/'; C='/home/claude/vo/cast/'
P=dict(kv.split('=') for kv in sys.argv[1:])
for k,s in P.items():
    w,sr=sf.read(f'{R}{k}_{s}.wav',dtype='float32'); n=int(sr*.02); m=len(w)//n; e=np.sqrt((w[:m*n].reshape(m,n)**2).mean(1)); on=np.where(e>e.max()*.04)[0]; w=w[max(0,on[0]*n-int(.05*sr)):(on[-1]+1)*n+int(.12*sr)]; v=e[e>e.max()*.18]; w=np.clip(w*10**(-21/20)/np.sqrt((v**2).mean()),-.98,.98); sf.write(C+k+'.wav',w,sr,subtype='PCM_16'); print(k,s,round(len(w)/sr,1),'秒')
