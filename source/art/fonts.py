import glob,re,subprocess,sys,json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
FD='/home/claude/w/fonts/'; OUT='/home/claude/w/dist/a/'
t=''.join(open(f,encoding='utf8').read() for f in glob.glob('/home/claude/w/src/*.js')+glob.glob('/home/claude/w/src/*.css')+['/home/claude/w/voice/lines.txt','/home/claude/w/src/index.html'])
ch=set(c for c in t if ord(c)>0x2000)|set(chr(i) for i in range(32,127))|set('，。、！？：；「」『』《》（）…—～．·％＋－×÷＝○●〇零一二三四五六七八九十百千萬元')
def sub(src,o,cs):
    open('/tmp/ch.txt','w').write(''.join(sorted(cs))); subprocess.run([sys.executable,'-m','fontTools.subset',src,'--text-file=/tmp/ch.txt','--flavor=woff2','--layout-features=*','--output-file='+OUT+o+'.woff2','--drop-tables+=meta'],check=True,stderr=subprocess.DEVNULL)
have=set(TTFont(FD+'ReggaeOne-Regular.ttf').getBestCmap()); miss=set(c for c in ch if ord(c) not in have)
import os
if not os.path.exists('/tmp/nb.ttf'): f=TTFont(FD+'NotoSansTC[wght].ttf'); instancer.instantiateVariableFont(f,{'wght':860},inplace=True); f.save('/tmp/nb.ttf')
sub(FD+'ReggaeOne-Regular.ttf','rg',ch); sub('/tmp/nb.ttf','nb',miss); sub(FD+'LXGWWenKaiTC-Bold.ttf','kt',ch)
print('字數',len(ch),'補字',len(miss),{o:os.path.getsize(OUT+o+'.woff2')//1024 for o in('rg','nb','kt')})
