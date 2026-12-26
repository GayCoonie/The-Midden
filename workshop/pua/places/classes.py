"""classes.py - how large each stored pen path is written in Fieldhand, and with which settings of the pen.
Wodewose's letters are .87 times as large here, East Asian signs keep their square, pictures get the size of Fieldhand's own, and pieces that people build pictures from fill Fieldhand's cell."""
import sys; sys.path.insert(0,'/home/claude/w/code')
from ucd import block
K=.87                                     # Wodewose's x is 497 high and its capitals 722, Fieldhand's 420 and 690
EAST={'han','kana','hangul','jamo','sini','xkhi','xjur','sealx'}
BASE='AXIS=0 R=2.5 CELL=4 TOL=1.3 MINA=60 RHO=.30 HMIN=8 '
PEN={'HAN':'H=49 TOL=1.8 WEDGE=46 PCT=.46 SWAY=16 CLIMB=.07 LEAN=.03 TRY=5 TIE=.1 HOOK=1.5',
     'HGL':'H=50 TOL=1.6 WEDGE=46 PCT=.46 SWAY=20 CLIMB=.09 LEAN=.05 TRY=8 TWIN=10 JOIN=14 TIE=.2',
     'KAN':'H=50 WEDGE=46 PCT=.46 NEAR=30 SWAY=14 CLIMB=.05 LEAN=.03 TRY=5 TWIN=22 JOIN=45 TRIM=240 TIE=.45 HOOK=1.5',
     'SEA':'H=48 TOL=1.8 WEDGE=46 PCT=.46 SWAY=12 CLIMB=.03 LEAN=.02 TRY=5 TIE=.1',
     'SCR':'H=55 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5',          # letters that stand by themselves
     'JOI':'H=55 SWAY=8 TRY=5',                                # letters that join or hang from a line: nothing may tilt
     'HIS':'H=54 SWAY=12 CLIMB=.04 LEAN=.03 TRY=5',
     'EGY':'H=50 TOL=1.6 SWAY=8 TRY=3',
     'EGB':'H=50 TOL=1.6 SWAY=6 TRY=3 WEDGE=40 PCT=.60 RHO=.24 KAP=1.5',      # the core hieroglyphs, traced from thinner lines
     'SYM':'H=50 SWAY=8 TRY=3',
     'EMO':'H=44 SWAY=8 HMIN=6 CELL=3 TOL=1.2 TRY=3',
     'CEL':'H=47 HMIN=5 SWAY=0 TRY=3',
     'ZIG':'H=55 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.46',      # letters written leg by leg, see zig.py
     'CR1':'H=50 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 RHO=.42',     # crowded letters, see crowded.py
     'CR2':'H=46 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 RHO=.46',
     'LOO':'H=50 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.60',      # letters with small loops: a loop must not make the whole letter thin
     'LV1':'H=50 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.46',      # for level.py: each cares less about the tightest spot of a letter
     'LV2':'H=50 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.60',
     'LV3':'H=51 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.75',
     'LV4':'H=52 SWAY=12 CLIMB=.05 LEAN=.03 TRY=5 WEDGE=46 PCT=.90',
     'JL2':'H=51 SWAY=8 TRY=5 WEDGE=46 PCT=.60',      # the same for letters that join or hang from a line: nothing may tilt
     'JL3':'H=52 SWAY=8 TRY=5 WEDGE=46 PCT=.75',
     'JL4':'H=53 SWAY=8 TRY=5 WEDGE=46 PCT=.90',
     'JO2':'H=46 SWAY=8 TRY=5 RHO=.42',
     'SEG':'H=44 HMIN=5 SWAY=0 TRY=3'}                      # digits made of short bars
STORE={'han':'HAN','xkhi':'HAN','sini':'HAN','hangul':'HGL','jamo':'HGL','xjur':'HGL','kana':'KAN','sealx':'SEA','his':'HIS','xegy':'EGY','NotoSansSignWriting':'SYM','NotoSansDuployan':'SYM','NotoMusic':'SYM','NotoZnamennyMusicalNotation':'SYM','xMusic':'SYM','NotoSansSymbols':'SYM','NotoSansSymbols2':'SYM','NotoSansMono':'SYM','xgeo':'SYM','proc':'CEL','NotoEmoji':'EMO'}
PICT={'Miscellaneous Symbols and Pictographs','Emoticons','Supplemental Symbols and Pictographs','Symbols and Pictographs Extended-A','Transport and Map Symbols'}
LEGACY={'Symbols for Legacy Computing','Symbols for Legacy Computing Supplement'}
EM=set(range(0x1fb3c,0x1fbc5))            # drawn for a square cell in Wodewose
TONE={0x302a:(0,-120),0x302b:(0,880),0x302c:(1000,880),0x302d:(1000,-120),0x302e:(900,355),0x302f:(900,355)}
def place(store,c=None,adv=0.):
    """(sx, sy, dx, dy, name of the pen's settings): x' = sx*x+dx, y' = sy*y+dy"""
    if store=='kana' and c is not None and 0x302a<=c<=0x302f:          # tone dots, smaller than in Wodewose, in the corner where they belong
        x,y=TONE[c]; return .62,.62,x*.38,y*.38,'KAN'
    if store in EAST: return 1.,1.,0.,0.,STORE[store]
    b=block(c) if c is not None else None
    if b in LEGACY:
        if c in EM: return .62,1.,0.,-57.,'CEL'                 # 1000 x 1000 from -163 on -> 620 x 1000 from -220 on
        if adv and abs(adv-600)<30: return 620/600,1000/1250,0.,300*1000/1250-220,'CEL'
        return K,K,0.,20.,'SEG' if 0x1fbf0<=c<=0x1fbf9 else 'SYM'
    if b in PICT:
        if adv>1200 or store in('NotoEmoji',): return .76,.76,0.,390-342*.76,'EMO'
        return .9,.9,0.,385-359*.9,'EMO'
    if b=='Mahjong Tiles': return 1.04,1.04,0.,387-334*1.04,'EMO'
    if b in('Playing Cards','Domino Tiles','Chess Symbols'): return .97,.97,0.,8.,'EMO'
    return K,K,0.,0.,STORE.get(store,'SCR')
