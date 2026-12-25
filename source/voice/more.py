import sys,gen
from lines import load
ids=sys.argv[2:]
for x in load():
    if x['id'] in ids: q=gen.rec(x,int(sys.argv[1])); print(x['id'],x['text'],'→',q['h'],q['s'],flush=True)
print('完成')
