"""pocket.py - binds the playground into one file (page/pocket.html) that opens from a phone or a stick with nothing beside it.
It carries the whole core slice of the three families, color for the letters and the emoji, and every character that the page's own texts use."""
import os,sys,re,json,base64,subprocess
from collections import Counter
sys.path.insert(0,'/home/claude/w/code')
exec(open('/home/claude/w/code/webfonts.py').read().split("if __name__=='__main__':")[0])
import build_page as bp
P='/home/claude/w/page/'; OUT='/tmp/wf/'
s=bp.rd('data.js'); i=s.index('window.MIDDEN=')+14; DATA=json.loads(s[i:s.index('window.MIDDEN_Z')].rstrip().rstrip(';'))
txt=''.join(r[2] for k in ('raccoon','old','autonyms','invented') for r in DATA[k])+bp.rd('src/page.js')+bp.rd('src/page.html'); need={ord(c) for c in txt if ord(c)>32}
EMOJI={'Miscellaneous Symbols and Pictographs','Emoticons','Supplemental Symbols and Pictographs','Symbols and Pictographs Extended-A','Transport and Map Symbols','Miscellaneous Symbols','Dingbats','Playing Cards','Ornamental Dingbats'}
LET={'Basic Latin','Latin-1 Supplement','Latin Extended-A','General Punctuation','Greek and Coptic'}
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def facep(fam,path,cps): return "@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');font-display:swap;unicode-range:%s}"%(fam,b64(path),rng(cps))
faces=[]; gradient=[]; flat=[]; have=None; tot={}
for fam,k in KEY.items():
    core=cm(f'{fam}-Variable.ttf'); faces.append(facep(fam,P+f'fonts/{k}-core.woff2',core)); tot[k+'-core']=os.path.getsize(P+f'fonts/{k}-core.woff2'); mine=set(core)
    col={c for c in cm(f'{fam}-Color.ttf') if block(c) in EMOJI|LET or 0x400<=c<0x460 or c in need or 0x10ff80<=c<0x10ff90 or c in(0x200d,0xfe0f,0x1e9e,0x18f,0x292,0x21d)}
    for f,n,L in (('-Color.ttf','-pcolor',gradient),('-ColorFlat.ttf','-pflat',flat)): cut(fam+f,col,k+n); L.append(facep(fam+' Color',OUT+k+n+'.woff2',col)); tot[k+n]=os.path.getsize(OUT+k+n+'.woff2')
    for v in ('-Regular','Old-Regular','HanA-Regular','HanB-Regular','HanC-Regular','Signs-Regular','Duployan-Regular'):
        m=cm(f'{fam}{v}.ttf'); g={c for c in need if c in m and c not in mine}
        if v=='-Regular': g|={c for c in m if c not in mine and (block(c) in EMOJI or block(c) in('Arrows','Geometric Shapes','Miscellaneous Symbols and Arrows'))}
        if v=='HanA-Regular': g|={c for c in m if c not in mine and block(c) in('Hiragana','Katakana')}
        if v=='Old-Regular': g|={c for c in m if c not in mine and block(c) in('Runic','Ogham','Gothic','Old Italic')}
        if v=='-Regular': g|={c for c in m if c not in mine and block(c) in('Runic','Ogham','Gothic','Old Italic')}
        if not g: continue
        w=g|({0x200c,0x200d,0x25cc,0x20,0xa0} & m); n=k+'-p'+v[:-8].strip('-').lower()
        for sub,q,sc in split(f'{fam}{v}.ttf',w,'rest') if v in('-Regular','Old-Regular') else [('',w,None)]:      # a piece for each script, or HarfBuzz loses a part of the rules (see cut)
            if not q&g: continue
            x=n+('-'+sub if sub else ''); q&=g|JOIN|{0x20}; cut(f'{fam}{v}.ttf',q,x,sc); faces.append(facep(fam,OUT+x+'.woff2',q&g|(q&JOIN if sub else set()))); tot[n]=tot.get(n,0)+os.path.getsize(OUT+x+'.woff2')
        mine|=g
    have=mine if have is None else have&mine
G={c for n,r in DATA['blocks'] for a,b in r for c in range(a,b+1)}; ok=sorted(have&G); missing=sorted(c for c in need if c not in have and c in G)
R=[]
for c in ok:
    if R and R[-1][1]==c-1: R[-1][1]=c
    else: R.append([c,c])
h=bp.page('\n'.join(faces),'\n'.join(gradient),'\n'.join(flat),'\nwindow.POCKET='+json.dumps({'ranges':R},separators=(',',':'))+';\n')
open(P+'pocket.html','w',encoding='utf8').write(h); print({k:round(v/1e6,2) for k,v in tot.items()}); print('characters',len(ok),'missing from texts',[hex(c) for c in missing]); print('pocket.html',len(h.encode()))
