import re,hashlib,collections
def load(p='/home/claude/w/voice/lines.txt'):
    L=[]; who=None; dst=''; cnt=collections.Counter()
    for r in open(p,encoding='utf-8'):
        r=r.rstrip('\n')
        if not r.strip() or r.startswith('#'): continue
        m=re.match(r'\[(\w+)\]\s*(.*)',r)
        if m: who=m[1]; dst=re.sub(r'^（.*?）','',m[2]).strip(); cnt=collections.Counter(); continue
        k,rest=r.split(':',1); t,_,st=rest.partition('|'); k=k.strip(); t=t.strip(); st=st.strip()
        i=cnt[k]; cnt[k]+=1; L.append(dict(who=who,key=k,i=i,id=f'{who}.{k}.{i}',text=t,style=(st or dst),base=dst))
    return L
if __name__=='__main__':
    L=load(); c=collections.Counter(x['who'] for x in L); print(len(L),dict(c)); print(sum(len(re.sub(r'[^\u4e00-\u9fff]','',x['text'])) for x in L),'字')
    d=[k for k,n in collections.Counter(x['id'] for x in L).items() if n>1]; print('重複',d)
