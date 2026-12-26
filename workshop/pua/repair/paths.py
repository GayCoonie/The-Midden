"""paths.py - where the stored pen paths are, and which letters were already written anew by hand (newlines/apply.py)"""
import sys,os,pickle; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
from outl import read_skb
O='/home/claude/w/out/'; W=pickle.load(open(O+'where.pkl','rb'))
GIDS=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','xKirat','xGurung','xOlOnal','xBeria']
def written(s):
    """numbers of the letters that apply.py wrote anew. Letters that only got a knob don't count: they have more strokes than before, and all the old ones"""
    if s!='liv': return set()
    import zig; a,b=read_skb(O+'prehand/sk_liv.skb'),read_skb(O+'prebars/sk_liv.skb' if os.path.exists(O+'prebars/sk_liv.skb') else O+'sk_liv.skb'); out=set()
    for k in b:
        if a.get(k)==b[k]: continue
        p,q=zig.strokes(a[k]),zig.strokes(b[k]); xy=lambda s:[(round(v[0]),round(v[1])) for v in s.p]
        if [xy(s) for s in q[:len(p)]]!=[xy(s) for s in p]: out.add(k)
    return out
