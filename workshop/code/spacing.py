"""spacing.py - how wide the signs are that were read off pictures of other fonts. The width comes from the ink of this font: what was inked, plus the same margin on both sides.
Sets that stand in a grid (emoji, tiles, cards, chessmen) share one width, taken from the usual size in the set; only an odd wide one gets more room.
assemble.py and color.py use it. No advance width of a source font is used there."""
import numpy as np
from ucd import NAME,block
EMOJI=1300; SIDE={'W':52,'R':58}; GRID={'Mahjong Tiles','Domino Tiles','Playing Cards','Chess Symbols'}; READ={'NotoEmoji','NotoSansSymbols2','NotoSansSymbols','NotoSansMono','NotoMusic','NotoZnamennyMusicalNotation','xMusic','xScheh','liv','his','NotoSerifKhojki','NotoSerifTibetan','NotoSansDuployan'}
# Pieces that people put together keep their places to each other, so all pieces of a set are moved by the same amount. A number is the cell of the set, where they meet at the sides; without one, the cell is the whole set and a margin
SETS=[((0x2320,0x2321,0x23ae),None),(range(0x239b,0x239e),None),(range(0x239e,0x23a1),None),(range(0x23a1,0x23a4),None),(range(0x23a4,0x23a7),None),(range(0x23a7,0x23ae),None),((0x23af,),1000),((0x23b0,0x23b1),None),((0x23b2,0x23b3),None),
      ((0x23b7,0x23b8,0x23b9),None),(range(0x23ba,0x23be),600),(range(0x23be,0x23cd),700),(range(0x1fbf0,0x1fbfa),None)]
EM=set(range(0x1fb3c,0x1fbc5))      # block pieces that fill an em from edge to edge: they stay where they are in it
def sets(box,side):
    """box: {code point: (ink from, ink to)} -> the same as widths, for pieces only"""
    out={c:(1000,0) for c in box if c in EM}
    for cs,cell in SETS:
        cs=[c for c in cs if c in box]
        if not cs: continue
        a,b=min(box[c][0] for c in cs),max(box[c][1] for c in cs); w=cell or b-a+2*side; out.update({c:(w,round((w-a-b)/2)) for c in cs})
    return out
def group(store,c,adv):
    if store=='NotoEmoji' or store in('xgeo','xcomp') and abs(adv-1270)<2: return 'emoji'      # people put together here and the new emoji stand among the others
    b=block(c)
    if b in GRID: return b+(' across' if 'HORIZONTAL' in NAME[c] else '')
    return None
def widths(st,items):
    """items: [(code point, store, outline)] -> {code point: (advance, shift to the right)}"""
    box={c:(int(g.x.min()),int(g.x.max())) for c,s,g in items if len(g.x) and (s in READ or group(s,c,g.adv)=='emoji')}; G={}; out={}
    for c,s,g in items:
        k=group(s,c,g.adv)
        if c in box and k: G.setdefault(k,[]).append(box[c][1]-box[c][0])
    cell={k:EMOJI if k=='emoji' else (int(np.percentile(v,75))+SIDE[st]+9)//10*10 for k,v in G.items()}
    for c,s,g in items:
        if c not in box: continue
        a,b=box[c]; k=group(s,c,g.adv); w=max(cell[k],b-a+40) if k else b-a+2*SIDE[st]; out[c]=(w,round((w-(b-a))/2)-a)
    out.update(sets(box,SIDE[st])); return out
