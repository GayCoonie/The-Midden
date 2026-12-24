"""mufifree.py - the medieval characters (MUFI) of a family's Scholar file whose places are free in the shared layout: the same outlines, for the main file."""
import os,sys,csv,json; from parts import *; from fontTools.ttLib import TTFont
def codes(cm,taken):
    M={int(k,16) for k in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/regnames.json'))}; C={int(r['codepoint'],16) for r in csv.DictReader(open('/mnt/project-files/private-use-characters/catrinity-characters.csv',encoding='utf8'))}
    return [c for c in sorted(cm) if (0xE000<=c<=0xF8FF) and c not in taken and c not in M and c not in C and not 0xE000<=c<=0xE00F]
def table(st,taken):
    fam_={'goth':'/home/claude/goth/family/Wodewose','insular':'/home/claude/ins/family/Wuduwasa'}.get(os.environ.get('HAND',''),'/home/claude/ringw/family/Ringmend'); f=TTFont(fam_+'Scholar-Regular.ttf'); cm=f.getBestCmap(); gs=f['glyf']; hm=f['hmtx'].metrics; gd=f['GDEF'].table.GlyphClassDef.classDefs if 'GDEF' in f else {}; D={}
    for c in codes(cm,taken):
        n=cm[c]; co,en,fl=gs[n].getCoordinates(gs); a=hm[n][0]; x=np.array([p[0] for p in co],float); y=np.array([p[1] for p in co],float); mark=None
        if not len(x): continue
        if gd.get(n)==3 or a==0:
            cy=(y.min()+y.max())/2; mark='top' if cy>430 else 'bottom' if cy<-20 else 'mid'; x=x-(x.min()+x.max())/2
        o=Outline(); o.x,o.y=np.rint(x).astype(np.int32),np.rint(y).astype(np.int32); o.on=np.array(fl,np.uint8)&1; o.ends=np.array(en,np.int64); o.dx=o.dy=None; o.adv=0 if mark else a; D[c]=dict(k='copy',g=o,adv=o.adv,mark=mark)
    return D
if __name__=='__main__':
    st=sys.argv[1]; D=table(st,set()); print(len(D),sum(1 for r in D.values() if r['mark']),['%X'%c for c,r in D.items() if r['mark']])
