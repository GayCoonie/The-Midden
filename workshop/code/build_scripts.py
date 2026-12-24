"""build_scripts.py - takes each open script font, keeps its shaping logic, and turns every one of its glyphs into pen paths."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,time,subprocess,json,os,struct,random
from fontTools import subset
from fontTools.ttLib import TTFont
from outl import *
from ucd import *
import cov
O='/home/claude/w/out/'; N='/home/claude/w/src/noto/'
os.makedirs(O+'sub',exist_ok=True)
t0=time.time()
LGCB=set(cov.B)-{'Dingbats','Mathematical Operators','Arrows','Alphabetic Presentation Forms','Supplemental Punctuation','General Punctuation','Currency Symbols','Letterlike Symbols','Combining Diacritical Marks for Symbols'}
RULE=set(c for c in GRAPHIC if cov.FW.glyph(c)) & set(c for c in GRAPHIC if cov.FR.glyph(c))
RANY=set(c for c in GRAPHIC if cov.FW.glyph(c)) | set(c for c in GRAPHIC if cov.FR.glyph(c))
LGC=set(c for c in GRAPHIC if block(c) in LGCB)
import numpy as np
hank=set(k for f in('sk_han','sk_sini','sk_kana','sk_hangul','sk_jamo') for k in read_skb(O+f+'.skb') if k<0x110000)
SRC=[ # name, path, options
('lgcx',N+'megamerge/NotoSansLiving-Regular.ttf',{'sym':0,'plainset':1}),('lgcy',N+'megamerge/NotoSansHistorical-Regular.ttf',{'plainset':1}),('lgcz',N+'fonts/NotoSerif/unhinted/ttf/NotoSerif-Regular.ttf',{'plainset':1}),
('NotoSansTifinagh',N+'fonts/NotoSansTifinagh/unhinted/ttf/NotoSansTifinagh-Regular.ttf',{'only':['Tifinagh']}),      # the merged font below has a Tuareg variant of this script, in which yi and yay, and yab and yah, look the same
('NotoSansSinhala',N+'fonts/NotoSansSinhala/unhinted/ttf/NotoSansSinhala-Regular.ttf',{'only':['Sinhala']}),      # the merged font below has none of the joined letters of this script
('liv',N+'megamerge/NotoSansLiving-Regular.ttf',{}),('his',N+'megamerge/NotoSansHistorical-Regular.ttf',{}),
]+[(k,N+f'fonts/{k}/unhinted/ttf/{k}-Regular.ttf',{}) for k in ('NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSansDuployan','NotoSerifKhojki','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','NotoTraditionalNushu')]+[
('NotoMusic',N+'fonts/NotoMusic/unhinted/ttf/NotoMusic-Regular.ttf',{'sym':1}),('NotoZnamennyMusicalNotation',N+'fonts/NotoZnamennyMusicalNotation/unhinted/ttf/NotoZnamennyMusicalNotation-Regular.ttf',{'sym':1}),
('NotoSansSymbols2',N+'fonts/NotoSansSymbols2/unhinted/ttf/NotoSansSymbols2-Regular.ttf',{'sym':1}),('NotoSansSymbols',N+'fonts/NotoSansSymbols/unhinted/ttf/NotoSansSymbols-Regular.ttf',{'sym':1}),
('NotoEmoji','/home/claude/w/src/NotoEmoji.ttf',{'sym':1}),('NotoSansMono',N+'fonts/NotoSansMono/unhinted/ttf/NotoSansMono-Regular.ttf',{'sym':1})]
EMOJIFIRST=set()
for l in open(B+'emoji-data.txt',encoding='utf8'):
    l=l.split('#')[0].strip()
    if l and l.endswith('Emoji'): 
        r=l.split(';')[0].strip().split('..'); EMOJIFIRST|=set(range(int(r[0],16),int(r[-1],16)+1))
taken=set(); plan={}
have=RULE|hank
keepctl={0x200c,0x200d,0x25cc,0x34f,0x200b,0x2060}
# control characters and format signs that the shaping rules of a part look at. They came in after the first run, by way of regrow.py; a fresh run cuts them right away
CTL={'liv':{*range(0x600,0x606),0x6dd,0x70f,0x890,0x891,0x8e2,0x180b,0x180c,0x180d,0x180e,0x180f,0x202f,0xfe00},'his':{0xfe00,0x110bd,0x110cd},'NotoSansDuployan':{0x1bca0,0x1bca1,0x1bca2,0x1bca3}}
def closure(name,path,cs,sym):
    f=TTFont(path)
    if 'fvar' in f:
        from fontTools.varLib import instancer; f=instancer.instantiateVariableFont(f,{a.axisTag:a.defaultValue for a in f['fvar'].axes})
    opt=subset.Options(); opt.layout_features=['*']; opt.glyph_names=True; opt.notdef_outline=True; opt.hinting=False; opt.name_IDs=['*']; opt.drop_tables+=['vhea','vmtx','VORG','BASE','meta','MATH','JSTF','STAT','DSIG']; opt.recalc_bounds=False; opt.layout_closure=not sym; opt.legacy_kern=False; opt.ignore_missing_glyphs=True; opt.ignore_missing_unicodes=True; opt.prune_unicode_ranges=False; opt.prune_codepage_ranges=False
    if sym: opt.layout_features=[]
    s=subset.Subsetter(opt); s.populate(unicodes=sorted(cs|(keepctl|CTL.get(name,set()) if not sym else set()))); s.subset(f); f.save(O+f'sub/{name}.ttf'); return f
only=sys.argv[1:] 
for name,path,o in SRC:
    cm=set(TTFont(path,lazy=True).getBestCmap()); cs={c for c in cm if c in GSET and c not in have and c not in taken}
    if name in('liv','his'): cs-=EMOJIFIRST&set(TTFont('/home/claude/w/src/NotoEmoji.ttf',lazy=True).getBestCmap())
    if name=='NotoSansSymbols2': cs-=set(in_block('Box Drawing')+in_block('Block Elements')+in_block('Braille Patterns'))
    if o.get('plainset'): cs&=LGC|RANY
    cs={c for c in cs if block(c) not in('Box Drawing','Block Elements','Braille Patterns')}
    if o.get('only'): cs={c for c in cs if block(c) in o['only']}
    if not cs: continue
    taken|=cs; plan[name]=sorted(cs)
json.dump(plan,open(O+'plan.json','w'))
print({k:len(v) for k,v in plan.items()},'sum',sum(len(v) for v in plan.values()),round(time.time()-t0,1),flush=True)
rest=[c for c in GRAPHIC if c not in have and c not in taken]
import collections
print('left',len(rest),collections.Counter(block(c) for c in rest).most_common(70)); json.dump(rest,open(O+'left.json','w'))
if 'plan' in only: sys.exit()
rng=random.Random(5); info={}; USUAL=json.load(open('/home/claude/w/data/usual_width.json')) if os.path.exists('/home/claude/w/data/usual_width.json') else {}
for name,path,o in SRC:
    if name not in plan or (only and name not in only): continue
    sym=o.get('sym'); f=closure(name,path,set(plan[name]),sym or o.get('plainset')); gs=f.getGlyphSet(); order=f.getGlyphOrder(); k=1000/f['head'].unitsPerEm
    recs=[]; names=[]
    for i,g in enumerate(order):
        p=polys(gs,g,k)
        if not p: continue
        recs.append((i,p,gs[g].width*k)); 
    smp=rng.sample(recs,min(90,len(recs))); write_skb('/tmp/s0.skb',[packpoly(i,p,a,0,4) for i,p,a in smp]); subprocess.run(['./skel','/tmp/s0.skb','/tmp/s1.skb','BLOB=9999'],check=True)
    W=[]
    for d in read_skb('/tmp/s1.skb').values():
        ns=struct.unpack_from('<H',d,18)[0]; q=20
        for _ in range(ns):
            kk,n=struct.unpack_from('<BxxxH',d,q); q+=10; a=np.frombuffer(d,'<f4',3*n,q); q+=12*n
            if kk==0: W+=list(a[2::3])
    rr=float(np.median(W))*45 if W else 45
    rr=USUAL.get(name,{}).get('rref',rr)      # the sample above depends on which glyphs are in the cut, so the value of the first run is kept in data/usual_width.json
    write_skb(O+f'raw_{name}.skb',[packpoly(i,p,a,rr,2 if sym else 0) for i,p,a in recs]); subprocess.run(['./skel',O+f'raw_{name}.skb',O+f'sk_{name}.skb'],check=True)
    info[name]={'glyphs':len(order),'inked':len(recs),'rref':round(rr,1)}; print(name,info[name],round(time.time()-t0,1),flush=True)
