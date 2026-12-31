# 每句台詞的表情（可用 a>b：先 a 再 b）和嘴型
import re,zlib
from pypinyin import lazy_pinyin,Style
R=[('說溜嘴','beam>panic'),('忍不住笑','press>hearty'),('裝哭','plead>side'),('裝傻','wow>whist'),('裝沒事','whist>side'),('裝不好意思','melt>flutter'),('假裝受傷','plead>side'),('假裝生氣','scold>side'),('壞笑|冷笑','tease>smirk'),('冷淡，嘲諷|嘲諷|不屑','sniff>smirk'),('冷淡，懷疑|懷疑','sus'),('害羞，結巴|害羞，慌張','panic>shy'),('害羞','shy'),('不好意思','awk>shy'),('快睡著|很睏|睡著','doze'),('驚恐|驚慌|嚇到|慌張|緊張|著急|趕|害怕','panic'),('震怒|生氣|憤怒|大吼','rage'),('兇，不滿|不滿|不悅|嚴厲|威脅|不耐煩','glare'),('兇，大聲|兇','scold'),('心痛|想哭|絕望|大哭','sob'),('感動，壓抑','melt>sniff'),('哽咽|感動，想哭','sob>melt'),('委屈|可憐|失落|懊惱','plead'),('心虛','awk>side'),('痛','ouch2'),('驚訝，動搖|錯愕|愣住|震驚','wow>gulp'),('驚訝|驚喜|突然','wow'),('疑惑|疑問|被繞暈|被說服','puzz'),('大笑','cackle>gloat'),('炫耀|自戀|得意，笑|得意，壞笑','gloat>wink'),('得意','gloat'),('撒嬌|俏皮|可愛','flutter>wink'),('八卦','gossip>tease'),('神祕|偷偷|催促','gossip'),('佩服|爽快','wow>hearty'),('回憶','away>melt'),('感動|溫柔|溫暖|溫和|慈祥|心疼|關心|真誠|語重心長','melt'),('很醉','drunk>puzz'),('醉','drunk>hearty'),('熱情|豪邁|爽朗|開心|興奮|有精神|笑','hearty'),('大喊|大叫|大聲|霸氣|用力|豁出去','yellhappy'),('無奈|沒力|厭世','sigh'),('不服氣|不甘','sulk'),('冷酷|冷靜|平淡|冷淡|低沉','cool'),('認真','firm'),('打噴嚏','sneeze'),('打商量|好奇','tease')]
# 沒寫語氣的，看是哪一類台詞＋是誰
K=dict(ade=dict(atk='hearty wink>hearty tease',feint='tease>wink whist',idle='whist awk>side hearty puzz tease',hit='wow>ouch2 awk',block='panic hearty',ok='wow>gulp',_='hearty tease awk'),
qi=dict(atk='wink hearty flutter>wink',feint='flutter>wink beam',idle='tease beam pout flutter>wink',hit='pout wow',block='pout>tease',ok='beam',_='beam wink tease'),
yi=dict(atk='hearty hoho scold>hoho',feint='whist>side',idle='gossip>tease hoho beam>puzz',hit='wow>scold',block='scold',ok='gloat',sp='whist>side',w2='tease>side',_='hoho gossip>tease beam'),
jiu=dict(atk='hearty drunk>hearty cackle',stuff='hearty wink>hearty gossip',idle='drunk>hearty hearty>puzz tease',hit='wow>hearty',block='scold>hearty',ok='cackle',_='hearty drunk>hearty wink'),
lin=dict(atk='cool smirk firm',idle='sus cool>smirk sniff',hit='twitch',block='cool',ok='smirk',sp='think2',eq='smirk',_='cool smirk firm'),
hao=dict(atk='gloat firm>gloat hearty',idle='gloat>wink firm',hit='panic',block='sniff>glare',ok='cackle>gloat',_='gloat firm'),
bo=dict(_='glare cool sniff'),
ma=dict(atk='hoho melt beam',stuff='gossip>wink melt',feed='beam>melt hearty',hanky='think2>beam',idle='melt puzz>beam away>melt',hit='plead',hold='melt',ok='gloat>wink',_='melt hoho beam'),
nv=dict(atk='scold',stuff='scold>smirk',dish='firm>gloat hearty',idle='sniff>smirk firm>melt tease',hit='wow>smirk',block='scold',ok='gloat',_='firm>smirk scold>melt smirk'),
kid=dict(k1='awk',k2='awk>puzz',take='awk>side',idle='sigh',job='sigh',tip='gossip',got='awk>beam',duo='yellhappy',duoa='sigh puzz',m='gossip>beam',_='awk sigh>side gossip'),
pal=dict(_='hearty gossip>tease'),small=dict(_='firm beam>firm'))
O={'ade.idle.5':'wow>wink','ade.r2.0':'yellhappy>gulp','ade.ult.0':'yellhappy','qi.sig.0':'flutter>wink','yi.caught.1':'puzz>whist','jiu.q1c.0':'wow>panic','jiu.q2c.0':'panic','lin.q2b.0':'press>hearty','lin.p6.0':'wow>shy','hao.idle.7':'firm>dead','hao.lose.0':'sob','ma.candy.0':'wow>hoho','ma.idle.6':'puzz>beam','nv.q2c.0':'sniff>melt','nv.x7.0':'wow>melt','bo.lose.0':'cool>melt','bo.hm.2':'puzz','bo.hm.3':'smirk','bo.sig.2':'melt'}
def emo(x):
    i=x['id']; w=x['who']; w=x['key'] if w=='ending' else w
    if i in O: return O[i]
    if w in('nar','me','me2','crowd'): return ''
    st=x['style'] if x['style']!=x['base'] else ''
    for p,e in R:
        if st and re.search(p,st): return e
    if w=='ending': return 'yellhappy'
    d=K.get(w,{}); k=x['key']; L=(d.get(k) or d.get(re.sub(r'\d.*$','',k)) or d.get('_') or 'beam').split()
    return L[(x['i']+zlib.crc32(k.encode()))%len(L)]
def vis(t):
    o=''
    for c in re.findall(r'[\u4e00-\u9fff]|[，。！？…、：—]+',t):
        if not '\u4e00'<=c<='\u9fff': o+=' '; continue
        a=lazy_pinyin(c,style=Style.FINALS,strict=False)[0]; b=lazy_pinyin(c,style=Style.INITIALS,strict=False)[0]
        v='a' if 'a' in a else 'o' if 'o' in a else 'u' if ('u' in a or 'v' in a or a=='ü') and 'e' not in a else 'e' if 'e' in a else 'i'
        if v=='o' and 'ng' in a: v='u'
        o+=v.upper() if b in('b','p','m') else v
    return o.strip()
if __name__=='__main__':
    import sys; sys.path.insert(0,'/home/claude/w/voice'); from lines import load; import collections
    c=collections.defaultdict(collections.Counter)
    for x in load(): c[x['who']][emo(x)]+=1
    for k in c: print(k,dict(c[k]))
    print(vis('八方塞錢！收下就對了，我不要。'))
