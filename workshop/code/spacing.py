"""spacing.py - how wide the signs are that were read off pictures of other fonts. The width comes from the ink of this font: what was inked, plus the same margin on both sides.
Sets that stand in a grid (emoji, tiles, cards, chessmen) share one width, taken from the usual size in the set; only an odd wide one gets more room.
color.py uses it. No advance width of a source font is used there."""
import numpy as np
from ucd import NAME,block
EMOJI=1300; SIDE={'W':52,'R':58}; GRID={'Mahjong Tiles','Domino Tiles','Playing Cards','Chess Symbols'}; READ={'NotoEmoji','NotoSansSymbols2','NotoSansSymbols','NotoSansMono','NotoMusic','liv','his','NotoSerifKhojki','NotoSerifTibetan','NotoSansDuployan'}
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
    return out
