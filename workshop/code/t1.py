if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import subprocess
from outl import *
f=TTFont('/home/claude/w/src/noto/megamerge/NotoSansLiving-Regular.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap()
txt=["नमस्ते हिन्दी","العربية سلام","ไทย ខ្មែរ བོད","አማርኛ ಕನ್ನಡ","தமிழ் ગુજરાતી","עברית ქართული","Ωξψζ ЖЩЯф","ᏣᎳᎩ ᐃᓄᒃ","ꦗꦮ မြန်မာ"]
chars=[c for c in dict.fromkeys(''.join(txt)) if ord(c) in cm]
recs=[packpoly(ord(c),polys(gs,cm[ord(c)]),gs[cm[ord(c)]].width) for c in chars]
write_skb('/tmp/a.skb',recs); subprocess.run(['./skel','/tmp/a.skb','/tmp/b.skb'],check=True)
for st,par in (('W','H=47 FRAC=16 ROUGH=1.0 SLIT=1'),('R','H=64 HMIN=11 TOL=1.3 BLUR=2 TOOTH=0.17 GAPMIN=11 GAP=0.14 FLARE=0.22 PITCH=0.60 NMAX=3 MOAT=7 NICK=0.6 RHO=0.27')):
    subprocess.run(['./brush',st,'/tmp/b.skb','/tmp/b.oub']+par.split(),check=True); o=dict(read_oub('/tmp/b.oub'))
    sheet([[o.get(ord(c)) for c in l] for l in txt],f'/home/claude/w/wip/scripts_{st}_02.png',size=92,w=900,lead=1.42)
