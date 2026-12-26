"""webfonts.py - cuts the three families into WOFF2 slices a page can load as it needs them, and writes the stylesheet that ties each family back together."""
import os,re,sys,subprocess,json,time,shutil
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools import unicodedata as UD
from multiprocessing import Pool
from ucd import *
import closure
D='/home/claude/w/fonts/'; OUT='/home/claude/w/page/fonts/'; os.makedirs(OUT,exist_ok=True); TMP='/tmp/wf/'; os.makedirs(TMP,exist_ok=True)
FMT={c for c in range(0x110000) if False}
ACC={c for a,b in ((0x300,0x36f),(0x483,0x489),(0x1ab0,0x1aff),(0x1dc0,0x1dff),(0x20d0,0x20f0),(0xfe20,0xfe2f)) for c in range(a,b+1) if CAT.get(c) in('Mn','Me')}      # accents: a letter and its accent have to come from one file, so several slices carry them
JOIN={0x200c,0x200d,0x25cc,0x34f,0x202f,0xfe00}      # and so do the joiners and the dotted circle, because shaping rules look at them
BASE={ord(c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789#*'}      # plain letters and figures once more beside the arrows, rings and keycaps that sit on them. The first slice has no such signs
TONE=set(range(0x302a,0x3030))      # tone marks beside Han characters and Korean syllables: in every slice that has those
def cm(p): return set(TTFont(D+p,lazy=True).getBestCmap())
NAMED={'Newa','Orya','Sinh','Tibt'}      # so many joined letters that even one script is too much for HarfBuzz. closure.py names their glyphs to it
def cut(src,cps,dst,sc=None):
    """HarfBuzz follows about 35,000 rule steps when it cuts a font, and then it stops without a word and leaves out the rules that it has not seen. So a slice with rules takes one script (sc), and only the rules of that script"""
    face=hb.Face(hb.Blob.from_file_path(D+src)); i=hb.SubsetInput(); i.keep_everything(); u=i.unicode_set; u.clear(); u.update(cps); i.glyph_set.clear(); i.flags=hb.SubsetFlags.NOTDEF_OUTLINE
    if sc:
        tags={'DFLT','latn'}|{t for x in {UD.script(chr(c)) for c in cps} for t in UD.ot_tags_from_script(x)}; q=i.layout_script_tag_set; q.clear(); q.update(int.from_bytes(x.encode(),'big') for x in tags)
        if sc in NAMED: i.glyph_set.update(closure.glyphs(D+src,cps-ACC,UD.ot_tags_from_script(sc)))
    f=hb.subset(face,i); open(TMP+dst+'.ttf','wb').write(f.blob.data)
    subprocess.run(['woff2_compress',TMP+dst+'.ttf'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); shutil.move(TMP+dst+'.woff2',OUT+dst+'.woff2'); a=os.path.getsize(TMP+dst+'.ttf'); os.remove(TMP+dst+'.ttf'); return a,os.path.getsize(OUT+dst+'.woff2')
def rng(cps):
    cps=sorted(cps); R=[]
    for c in cps:
        if R and c<=R[-1][1]+1: R[-1][1]=c
        else: R.append([c,c])
    return ','.join('U+%X'%a if a==b else 'U+%X-%X'%(a,b) for a,b in R)
KEY={'Wodewose':'wode','Wuduwasa':'wudu','Ringmend':'ring'}
priv=lambda c: 0xe000<=c<0xf900 or c>=0xf0000      # private use: scripts that Unicode has no place for
PLAIN={'Latn','Grek','Cyrl','Zyyy','Zinh','Zzzz'}
NEEDS={0x200c:'Bhks Brah Deva Gran Khar Khoj Kthi Modi Mong Nand Newa Orya Sind Soyo Telu Tirh',0x200d:'Adlm Bali Beng Bhks Brah Buhd Chrs Deva Gong Gran Gujr Hano Khar Khmr Khoj Knda Kthi Lepc Mand Marc Modi Mong Newa Orya Phlp Sind Sinh Sogd Soyo Syrc Telu Tirh Zanb',0x34f:'Glag Newa Perm Sogd Soyo Tibt Tutg'}      # joiners that change something in the slice of a script. Everywhere else a browser hides them by itself, and naming them would make it fetch slices that it has no use for. `slicecheck.py joiners` finds this out
def split(src,cps,rest):
    """[(name, characters, script)]: a slice for each script that has rules of its own, one for the punctuation that several of them share, and the rest of the characters in one"""
    f=TTFont(D+src,lazy=True); T={r.ScriptTag for t in('GSUB','GPOS') if t in f for r in f[t].table.ScriptList.ScriptRecord}; by={}; o=[]; left=set(cps)
    for c in cps:
        if UD.script(chr(c)) not in PLAIN: by.setdefault(UD.script(chr(c)),set()).add(c)
    com={c for c in cps if UD.script(chr(c)) in('Zyyy','Zinh') and c not in ACC|JOIN|BASE|{0x20,0xa0}}; own={sc for sc,q in by.items() if len(q)>3 and set(UD.ot_tags_from_script(sc))&T}
    marks={c for c in com if UD.category(chr(c))[0] in 'ML'}; both={c for c in com-marks if len(own&UD.script_extension(chr(c)))>1}
    if len(both)>9: o.append(('shared',both|{0x20}&cps,None)); left-=both
    for sc in sorted(own): q=by[sc]|{c for c in com-both if sc in UD.script_extension(chr(c))}; o.append((sc.lower(),q|cps&(ACC|JOIN|{0x20}),sc)); left-=q
    return o+[(rest,left|cps&(ACC|JOIN),'rest')]
def plan(fam):
    """every slice of a family: (source font, characters, name of the slice, kind)"""
    k=KEY[fam]; jobs=[]; var=cm(f'{fam}-Variable.ttf'); m=cm(f'{fam}-Regular.ttf')
    sym={c for c in m if CAT.get(c,'')[:1]in('S','N') and block(c) in SYMB or block(c) in SYMB}
    zw={0x200c,0x200d,0x25cc,0x20,0xa0,0x34f}
    P=sorted(c for c in m-var if priv(c)); q=len(P)//3+1; m2={c for c in m if not priv(c)}
    scr=(m2-var-sym)|zw|(ACC&m)|BASE; own=lambda f,cps,rest: [(f,q,f'{k}-{n}',sc or 'x') for n,q,sc in split(f,cps,rest)]
    jobs+=[(f'{fam}-Variable.ttf',var,k+'-core','core'),(f'{fam}-Color.ttf',cm(f'{fam}-Color.ttf'),k+'-color','color'),(f'{fam}-ColorFlat.ttf',cm(f'{fam}-ColorFlat.ttf'),k+'-flat','flat'),*own(f'{fam}-Regular.ttf',scr,'scripts'),(f'{fam}-Regular.ttf',(sym-var)|{0x20,0xfe0f,0x200d},k+'-symbols','x'),*own(f'{fam}Old-Regular.ttf',cm(f'{fam}Old-Regular.ttf'),'old'),(f'{fam}Signs-Regular.ttf',cm(f'{fam}Signs-Regular.ttf'),k+'-signs','x'),(f'{fam}Duployan-Regular.ttf',cm(f'{fam}Duployan-Regular.ttf'),k+'-duployan','x')]
    jobs+=[(f'{fam}-Regular.ttf',set(P[i*q:(i+1)*q])|(zw&m),f'{k}-private{i+1}','x') for i in range(3)]
    for v,n in (('HanA',6),('HanB',8),('HanC',5)):
        c=sorted(x for x in cm(f'{fam}{v}-Regular.ttf')-{0x20} if x in TONE|ACC|JOIN or not(x in m and (x<0x2e80 or 0xff00<=x<0xfff0)))      # the Han files also carry letters and signs for programs that use one font at a time. The page has those already
        if v=='HanA':   # kana, punctuation and jamo travel with the commonest ideographs; Hangul syllables keep together
            hg=[x for x in c if 0xac00<=x<0xd7a4 or 0x1100<=x<0x1200 or 0xa960<=x<0xa980 or 0xd7b0<=x<0xd800]; a=[x for x in c if 0x3400<=x<0x4dc0]; u=[x for x in c if 0x4e00<=x<0xa000]; hs=set(hg+a+u); o=[x for x in c if x not in hs]; q=len(u)//3+1; L=[x+sorted(TONE&set(c)-set(x)) for x in(o+u[:q],u[q:2*q],u[2*q:],a,hg)]
        else: q=len(c)//n+1; L=[c[i:i+q] for i in range(0,len(c),q)]
        for i,x in enumerate(L,1): jobs.append((f'{fam}{v}-Regular.ttf',set(x),f'{k}-{v.lower()}{i}','x'))
    return jobs
KINDS={'x','core','color','flat'}      # any other kind is the script that the slice is for
def one(j): src,cps,dst,kind=j; t=time.time(); a,b=cut(src,cps,dst,None if kind in KINDS else kind); return dst,len(cps),a,'->',b,round(time.time()-t,1)
def main(fam,only=None):
    J=[]
    for j in plan(fam):
        if only and not re.search(only,j[2]): continue
        if os.path.exists(OUT+j[2]+'.woff2') and os.path.getmtime(OUT+j[2]+'.woff2')>os.path.getmtime(D+j[0]): print(j[2],'is up to date',flush=True)
        else: J.append(j)
    for src in {j[0] for j in J if j[3] in NAMED}: closure.table(D+src)      # read once, before the four workers want it
    with Pool(4) as p:
        for l in p.imap_unordered(one,sorted(J,key=lambda j:-len(j[1])),chunksize=1): print(*l,flush=True)
def face(name,dst,cps): return "@font-face{font-family:'%s';src:url(fonts/%s.woff2) format('woff2');font-display:swap;unicode-range:%s}"%(name,dst,rng(cps))
COMMON='Arab Taml Mlym Deva Sinh Beng Knda Gujr Telu Orya Mong Khmr Syrc'.split()      # living scripts whose letters often stand beside a joiner or share signs
def css(fam):
    k=KEY[fam]; out=[]; front=[]; taken=set(); info=[]; J=plan(fam); z=lambda j: os.path.getsize(OUT+j[2]+'.woff2') if os.path.exists(OUT+j[2]+'.woff2') else 0
    # Beside an accent, a joiner or a dotted circle, Chromium fetches one slice after another until it finds the letter as well. So their order matters: the core, symbols, the scripts of COMMON, and then the others, the small ones first
    own=[j for j in J if j[3] not in KINDS]; rest=[j for j in J if j not in own]; sy=next(j for j in rest if j[2].endswith('-symbols')); sh=[j for j in rest if j[2].endswith('-shared')]; J=[j for j in rest if j[3] in('core','color','flat')]+[sy]+sh+sorted((j for j in own if j[3]!='rest'),key=z)+[j for j in own if j[3]=='rest']+[j for j in rest if j[3]=='x' and j not in [sy]+sh]
    for src,cps,dst,kind in J:
        apart=kind in('color','flat'); g=cps if apart else {c for c in cps if c not in taken}
        if not apart: taken|=g
        if dst.endswith(('-scripts','-old','-signs','-duployan','-hana1','-hanc1')): g=g|(cps&(ACC|JOIN))
        if kind not in KINDS|{'rest'}: g=g-JOIN|{c for c in cps if UD.script(chr(c)) in('Zyyy','Zinh') and UD.category(chr(c))[0] in 'ML'}|{c for c in cps&(ACC|JOIN) if c not in JOIN or c==0x25cc or kind in NEEDS.get(c,'').split()}      # signs that several scripts write on their letters
        if kind in COMMON:      # the same slice once more in front of all others, without the accents
            front.append((COMMON.index(kind),face(fam,dst,g-ACC)))
        if dst.endswith('-scripts'): front.append((-3,face(fam,dst,BASE|{c for c in cps&ACC if c not in base}))); g=g|BASE      # arrows, rings and keycaps on plain letters
        elif not apart and dst!=k+'-core': g=g-{0x20e3}      # keycaps are for plain letters and figures
        if '-hana' in dst: g=g|(cps&TONE)
        if dst.endswith('-symbols'): g=g-{0x200d}      # no emoji changes in the plain fonts when a joiner stands beside it
        if not os.path.exists(OUT+dst+'.woff2'): print('no file yet for',dst); continue
        if apart: nm=fam+{'color':' Color','flat':' Color Flat'}[kind]
        else: nm=fam
        if kind=='core': front.append((-4,face(nm,dst,g))); base=g
        elif dst.endswith(('-symbols','-shared')): front.append((-2 if 'symb' in dst else -1,face(nm,dst,g)))
        else: out.insert(0,face(nm,dst,g))
        info.append({'file':dst+'.woff2','bytes':os.path.getsize(OUT+dst+'.woff2'),'chars':len(g),'from':src})
    out+=[f for _,f in sorted(front,reverse=True)]      # the last rule in a stylesheet goes first
    open(f'/home/claude/w/page/{k}.css','w').write('/* %s: %d slices, one family. OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0. See LICENSING.md\n   Safari and every iPhone draw %s Color without its colors. Use %s Color Flat for them */\n'%(fam,len(info),fam,fam)+'\n'.join(out)+'\n'); json.dump(info,open(f'/home/claude/w/page/{k}-slices.json','w'),indent=1); print(k+'.css',len(info),'slices',sum(i['bytes'] for i in info),'bytes')
SYMB={'Arrows','Mathematical Operators','Miscellaneous Technical','Control Pictures','Optical Character Recognition','Enclosed Alphanumerics','Box Drawing','Block Elements','Geometric Shapes','Miscellaneous Symbols','Dingbats','Miscellaneous Mathematical Symbols-A','Supplemental Arrows-A','Braille Patterns','Supplemental Arrows-B','Miscellaneous Mathematical Symbols-B','Supplemental Mathematical Operators','Miscellaneous Symbols and Arrows','Symbols for Legacy Computing Supplement','Miscellaneous Symbols Supplement','Znamenny Musical Notation','Byzantine Musical Symbols','Musical Symbols','Musical Symbols Supplement','Kaktovik Numerals','Mathematical Alphanumeric Symbols','Miscellaneous Symbols and Arrows Extended','Mahjong Tiles','Domino Tiles','Playing Cards','Enclosed Alphanumeric Supplement','Miscellaneous Symbols and Pictographs','Emoticons','Ornamental Dingbats','Transport and Map Symbols','Alchemical Symbols','Geometric Shapes Extended','Supplemental Arrows-C','Supplemental Symbols and Pictographs','Chess Symbols','Symbols and Pictographs Extended-A','Symbols for Legacy Computing','Variation Selectors','Variation Selectors Supplement','Phaistos Disc','Ancient Symbols','Ancient Greek Numbers','Rumi Numeral Symbols','Combining Diacritical Marks for Symbols','Letterlike Symbols','Number Forms'}
if __name__=='__main__':
    if sys.argv[1]=='css':
        for f in KEY: css(f)
    else: main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None); css(sys.argv[1])
