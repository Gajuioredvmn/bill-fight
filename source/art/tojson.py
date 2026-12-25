# 模型資料改成 json（壓縮後 base64），分享連結給別人時也讀得到
import glob,gzip,base64,os,zlib
D='/home/claude/w/dist/a/'; t=0
for f in sorted(glob.glob(D+'*.bin')):
    b=open(f,'rb').read(); o=f[:-4]+'.json'; z=base64.b64encode(zlib.compress(b,9)).decode(); open(o,'w').write('{"z":"'+z+'"}'); t+=os.path.getsize(o)
print(round(t/1e6,1),'MB')
