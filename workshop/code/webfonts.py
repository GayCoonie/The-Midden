"""webfonts.py - cuts the three families into WOFF2 slices a page can load as it needs them, and writes the stylesheet that ties each family back together."""
import os,re,sys,subprocess,json,time,shutil
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from ucd import *
D='/home/claude/w/fonts/'; OUT='/home/claude/w/page/fonts/'; os.makedirs(OUT,exist_ok=True); TMP='/tmp/wf/'; os.makedirs(TMP,exist_ok=True)
FMT={c for c in range(0x110000) if False}
ACC={c for a,b in ((0x300,0x36f),(0x483,0x489),(0x1ab0,0x1aff),(0x1dc0,0x1dff),(0x20d0,0x20f0),(0xfe20,0xfe2f)) for c in range(a,b+1) if CAT.get(c) in('Mn','Me')}      # accents: a letter and its accent have to come from one file, so several slices carry them
JOIN={0x200c,0x200d,0x25cc,0x34f,0x202f,0xfe00}      # and so do the joiners and the dotted circle, because shaping rules look at them
BASE={ord(c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789#*'}      # plain letters and figures once more beside the arrows, rings and keycaps that sit on them. The first slice has no such signs
TONE=set(range(0x302a,0x3030))      # tone marks beside Han characters and Korean syllables: in every slice that has those
def cm(p): return set(TTFont(D+p,lazy=True).getBestCmap())
def cut(src,cps,dst):
    face=hb.Face(hb.Blob.from_file_path(D+src)); i=hb.SubsetInput(); i.keep_everything(); u=i.unicode_set; u.clear(); u.update(cps); i.glyph_set.clear(); i.flags=hb.SubsetFlags.NOTDEF_OUTLINE; f=hb.subset(face,i); open(TMP+dst+'.ttf','wb').write(f.blob.data)
    subprocess.run(['woff2_compress',TMP+dst+'.ttf'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); shutil.move(TMP+dst+'.woff2',OUT+dst+'.woff2'); a=os.path.getsize(TMP+dst+'.ttf'); os.remove(TMP+dst+'.ttf'); return a,os.path.getsize(OUT+dst+'.woff2')
def rng(cps):
    cps=sorted(cps); R=[]
    for c in cps:
        if R and c<=R[-1][1]+1: R[-1][1]=c
        else: R.append([c,c])
    return ','.join('U+%X'%a if a==b else 'U+%X-%X'%(a,b) for a,b in R)
KEY={'Wodewose':'wode','Wuduwasa':'wudu','Ringmend':'ring'}
priv=lambda c: 0xe000<=c<0xf900 or c>=0xf0000      # private use: scripts that Unicode has no place for
def plan(fam):
    """every slice of a family: (source font, characters, name of the slice, kind)"""
    k=KEY[fam]; jobs=[]; var=cm(f'{fam}-Variable.ttf'); m=cm(f'{fam}-Regular.ttf')
    sym={c for c in m if CAT.get(c,'')[:1]in('S','N') and block(c) in SYMB or block(c) in SYMB}
    zw={0x200c,0x200d,0x25cc,0x20,0xa0,0x34f}
    P=sorted(c for c in m-var if priv(c)); q=len(P)//3+1; m2={c for c in m if not priv(c)}
    scr=(m2-var-sym)|zw|(ACC&m)|BASE; jobs+=[(f'{fam}-Variable.ttf',var,k+'-core','core'),(f'{fam}-Color.ttf',cm(f'{fam}-Color.ttf'),k+'-color','color'),(f'{fam}-ColorFlat.ttf',cm(f'{fam}-ColorFlat.ttf'),k+'-flat','flat'),(f'{fam}-Regular.ttf',scr,k+'-scripts','x'),(f'{fam}-Regular.ttf',(sym-var)|{0x20,0xfe0f,0x200d},k+'-symbols','x'),(f'{fam}Old-Regular.ttf',cm(f'{fam}Old-Regular.ttf'),k+'-old','x'),(f'{fam}Signs-Regular.ttf',cm(f'{fam}Signs-Regular.ttf'),k+'-signs','x'),(f'{fam}Duployan-Regular.ttf',cm(f'{fam}Duployan-Regular.ttf'),k+'-duployan','x')]
    jobs+=[(f'{fam}-Regular.ttf',set(P[i*q:(i+1)*q])|(zw&m),f'{k}-private{i+1}','x') for i in range(3)]
    for v,n in (('HanA',6),('HanB',8),('HanC',5)):
        c=sorted(x for x in cm(f'{fam}{v}-Regular.ttf')-{0x20} if x in TONE|ACC|JOIN or not(x in m and (x<0x2e80 or 0xff00<=x<0xfff0)))      # the Han files also carry letters and signs for programs that use one font at a time. The page has those already
        if v=='HanA':   # kana, punctuation and jamo travel with the commonest ideographs; Hangul syllables keep together
            hg=[x for x in c if 0xac00<=x<0xd7a4 or 0x1100<=x<0x1200 or 0xa960<=x<0xa980 or 0xd7b0<=x<0xd800]; a=[x for x in c if 0x3400<=x<0x4dc0]; u=[x for x in c if 0x4e00<=x<0xa000]; hs=set(hg+a+u); o=[x for x in c if x not in hs]; q=len(u)//3+1; L=[x+sorted(TONE&set(c)-set(x)) for x in(o+u[:q],u[q:2*q],u[2*q:],a,hg)]
        else: q=len(c)//n+1; L=[c[i:i+q] for i in range(0,len(c),q)]
        for i,x in enumerate(L,1): jobs.append((f'{fam}{v}-Regular.ttf',set(x),f'{k}-{v.lower()}{i}','x'))
    return jobs
def main(fam,only=None):
    for src,cps,dst,kind in plan(fam):
        if only and not re.search(only,dst): continue
        if os.path.exists(OUT+dst+'.woff2') and os.path.getmtime(OUT+dst+'.woff2')>os.path.getmtime(D+src): print(dst,'is up to date',flush=True); continue
        t=time.time(); a,b=cut(src,cps,dst); print(dst,len(cps),a,'->',b,round(time.time()-t,1),flush=True)
def css(fam):
    k=KEY[fam]; out=[]; taken=set(); info=[]
    for src,cps,dst,kind in plan(fam):
        apart=kind in('color','flat'); g=cps if apart else {c for c in cps if c not in taken}
        if not apart: taken|=g
        if dst.endswith(('-scripts','-old','-signs','-duployan','-hana1','-hanc1')): g=g|(cps&(ACC|JOIN))
        if dst.endswith('-scripts'): g=g|BASE
        if '-hana' in dst: g=g|(cps&TONE)
        if not os.path.exists(OUT+dst+'.woff2'): print('no file yet for',dst); continue
        info.append({'file':dst+'.woff2','bytes':os.path.getsize(OUT+dst+'.woff2'),'chars':len(g),'from':src})
        n=fam+{'color':' Color','flat':' Color Flat'}.get(kind,''); out.insert(0,"@font-face{font-family:'%s';src:url(fonts/%s.woff2) format('woff2');font-display:swap;unicode-range:%s}"%(n,dst,rng(g)))
    open(f'/home/claude/w/page/{k}.css','w').write('/* %s: %d slices, one family. OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0. See LICENSING.md\n   Safari and every iPhone draw %s Color without its colors. Use %s Color Flat for them */\n'%(fam,len(out),fam,fam)+'\n'.join(out)+'\n'); json.dump(info,open(f'/home/claude/w/page/{k}-slices.json','w'),indent=1); print(k+'.css',len(out),'slices',sum(i['bytes'] for i in info),'bytes')
SYMB={'Arrows','Mathematical Operators','Miscellaneous Technical','Control Pictures','Optical Character Recognition','Enclosed Alphanumerics','Box Drawing','Block Elements','Geometric Shapes','Miscellaneous Symbols','Dingbats','Miscellaneous Mathematical Symbols-A','Supplemental Arrows-A','Braille Patterns','Supplemental Arrows-B','Miscellaneous Mathematical Symbols-B','Supplemental Mathematical Operators','Miscellaneous Symbols and Arrows','Symbols for Legacy Computing Supplement','Miscellaneous Symbols Supplement','Znamenny Musical Notation','Byzantine Musical Symbols','Musical Symbols','Musical Symbols Supplement','Kaktovik Numerals','Mathematical Alphanumeric Symbols','Miscellaneous Symbols and Arrows Extended','Mahjong Tiles','Domino Tiles','Playing Cards','Enclosed Alphanumeric Supplement','Miscellaneous Symbols and Pictographs','Emoticons','Ornamental Dingbats','Transport and Map Symbols','Alchemical Symbols','Geometric Shapes Extended','Supplemental Arrows-C','Supplemental Symbols and Pictographs','Chess Symbols','Symbols and Pictographs Extended-A','Symbols for Legacy Computing','Variation Selectors','Variation Selectors Supplement','Phaistos Disc','Ancient Symbols','Ancient Greek Numbers','Rumi Numeral Symbols','Combining Diacritical Marks for Symbols','Letterlike Symbols','Number Forms'}
if __name__=='__main__':
    if sys.argv[1]=='css':
        for f in KEY: css(f)
    else: main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None); css(sys.argv[1])
