# 男女聲＋像不像本人：每一句都驗。exp：f 女 m 男 c 小孩
import sys,json,os,numpy as np,soundfile as sf,csv,glob
sys.path.insert(0,'/home/claude/w/voice'); import vt, sherpa_onnx as S
M='/home/claude/vo/m/'; D=glob.glob(M+'sherpa-onnx-ced*')[0]+'/'
tg=S.AudioTagging(S.AudioTaggingConfig(model=S.AudioTaggingModelConfig(ced=D+'model.int8.onnx',num_threads=2),labels=D+'class_labels_indices.csv',top_k=527))
sp=S.SpeakerEmbeddingExtractor(S.SpeakerEmbeddingExtractorConfig(model=M+'spk.onnx',num_threads=2))
SEX=dict(nar='m',me='m',me2='m',ade='m',jiu='m',hao='m',bo='m',kid='m',qi='f',yi='f',pal='f',lin='f',ma='f',nv='f',mef='f',mef2='f',small='c')
def tag(w,sr):
    x=vt.to16(w,sr); x=x/max(1e-4,np.abs(x).max())*.7
    while len(x)<16000*2.2: x=np.concatenate([x,np.zeros(1600,'float32'),x])
    s=tg.create_stream(); s.accept_waveform(16000,x); r={e.index:e.prob for e in tg.compute(s,527)}; g=lambda *i:max(r.get(k,0) for k in i)
    return dict(m=round(g(1),3),f=round(g(2),3),c=round(g(3),3))
def emb(w,sr):
    x=vt.to16(w,sr)
    while len(x)<16000*1.6: x=np.concatenate([x,np.zeros(800,'float32'),x])
    s=sp.create_stream(); s.accept_waveform(16000,x); s.input_finished(); e=np.array(sp.compute(s)); return e/np.linalg.norm(e)
C='/home/claude/vo/cast/'; _r={}
def refemb(k):
    if k not in _r: w,sr=sf.read(C+k+'.wav',dtype='float32'); _r[k]=emb(w,sr)
    return _r[k]
def check(who,w,sr,refk=None):
    t=tag(w,sr); k=refk or who; e=emb(w,sr); t['sim']=round(float(e@refemb(k)),2) if os.path.exists(C+k+'.wav') else None
    # 跟所有男生／女生聲紋比，看偏哪一邊
    a=max(float(e@refemb(q)) for q in ('nar','me','ade','jiu','hao','bo','kid')); b=max(float(e@refemb(q)) for q in ('qi','yi','pal','lin','ma','nv')); t['side']=round(b-a,2); return t
