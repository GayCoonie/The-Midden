"""regrow.py - cuts three Noto parts again, this time with the invisible characters that their shaping rules look at (Mongolian variation selectors and vowel
separator, Phags-pa variation selector, shorthand controls) and with the visible format signs of Arabic, Syriac and Kaithi. Outlines that exist already are
carried over by glyph name; only the new glyphs are traced and inked."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,struct,subprocess,os,re,sys
from fontTools import subset
from fontTools.ttLib import TTFont
from outl import *
from skb import read_oub
O='/home/claude/w/out/'; N='/home/claude/w/src/noto/'
EXTRA={'liv':(N+'megamerge/NotoSansLiving-Regular.ttf',[*range(0x600,0x606),0x6dd,0x70f,0x890,0x891,0x8e2,0x180b,0x180c,0x180d,0x180e,0x180f,0x202f,0xfe00],'SCR'),
 'his':(N+'megamerge/NotoSansHistorical-Regular.ttf',[0xfe00,0x110bd,0x110cd],'HIS'),
 'NotoSansDuployan':(N+'fonts/NotoSansDuployan/unhinted/ttf/NotoSansDuployan-Regular.ttf',[0x1bca0,0x1bca1,0x1bca2,0x1bca3],'SYM')}
keepctl={0x200c,0x200d,0x25cc,0x34f,0x200b,0x2060}
P={m[1]:m[2].split() for m in (re.match(r'(\w+)="(.*)"',l) for l in open('params.sh')) if m}
RREF={m[1]:float(m[2]) for m in re.finditer(r"(?m)^(\w+) \{.*'rref': ([\d.]+)",open(O+'scripts.log').read())}
def cut(path,cs):
    f=TTFont(path); opt=subset.Options(); opt.layout_features=['*']; opt.glyph_names=True; opt.notdef_outline=True; opt.hinting=False; opt.name_IDs=['*']; opt.drop_tables+=['vhea','vmtx','VORG','BASE','meta','MATH','JSTF','STAT','DSIG']; opt.recalc_bounds=False; opt.layout_closure=True; opt.legacy_kern=False; opt.ignore_missing_glyphs=True; opt.ignore_missing_unicodes=True; opt.prune_unicode_ranges=False; opt.prune_codepage_ranges=False
    s=subset.Subsetter(opt); s.populate(unicodes=sorted(cs|keepctl)); s.subset(f); return f
def rekey(blob,mp,oub):
    """new keys for every record of a store; returns the records"""
    n=struct.unpack_from('<I',blob,4)[0]; o=8; R=[]
    for _ in range(n):
        s=o
        if oub: h=struct.unpack_from('<IhhhhhHHh',blob,o); nc,npt,ax=h[6],h[7],h[8]; o+=20+2*nc+npt+4*npt+(4*npt if ax>0 else 0); k=h[0]
        else:
            k,_,_,_,_,ns=struct.unpack_from('<IIffHH',blob,o); o+=20
            for i in range(ns): o+=10+12*struct.unpack_from('<BBBBHf',blob,o)[4]
        R.append(struct.pack('<I',mp[k])+blob[s+4:o])
    assert o==len(blob); return R
def store(path,R,magic): open(path+'.tmp','wb').write(magic+struct.pack('<I',len(R))+b''.join(R)); os.replace(path+'.tmp',path)
plan=json.load(open(O+'plan.json'))
for name,(path,ex,cl) in EXTRA.items():
    sub=O+f'sub/{name}.ttf'; bak=O+f'sub1/{name}.ttf'; os.makedirs(O+'sub1',exist_ok=True)
    if not os.path.exists(bak): os.rename(sub,bak)
    old=TTFont(bak,lazy=True).getGlyphOrder(); f=cut(path,set(plan[name])|set(ex)); f.save(sub); new=f.getGlyphOrder(); ix={n:i for i,n in enumerate(new)}; lost=[n for n in old if n not in ix]; assert not lost,lost[:5]
    mp={i:ix[n] for i,n in enumerate(old)}; add=[n for n in new if n not in set(old)]; print(name,len(old),'->',len(new),'new:',len(add),add[:24],flush=True)
    gs=f.getGlyphSet(); k=1000/f['head'].unitsPerEm; recs=[]
    for n in add:
        p=polys(gs,n,k)
        if p: recs.append(packpoly(ix[n],p,gs[n].width*k,RREF.get(name,40),0))
    write_skb(O+f'raw_{name}_x.skb',recs); 
    if recs: subprocess.run(['./skel',O+f'raw_{name}_x.skb',O+f'sk_{name}_x.skb'],check=True)
    for ty,fn in (('sk',f'sk_{name}.skb'),('W',f'W_{name}.oub'),('R',f'R_{name}.oub')):
        b=O+'sub1/'+fn
        if not os.path.exists(b): os.rename(O+fn,b)
        blob=open(b,'rb').read(); R=rekey(blob,mp,ty!='sk')
        if recs:
            if ty=='sk': x=open(O+f'sk_{name}_x.skb','rb').read()
            else: subprocess.run(['./brush',ty,O+f'sk_{name}_x.skb',O+f'{ty}_{name}_x.oub']+P[cl+ty],check=True); x=open(O+f'{ty}_{name}_x.oub','rb').read()
            R+=rekey(x,{i:i for i in range(len(new))},ty!='sk')
        store(O+fn,R,blob[:4])
    print('  inked',len(recs),flush=True)
