"""mhand.py - the common signs of music the way a person writes them who copies music by hand with the pen of the letters: one sweep for the treble clef, a short scribble for a head,
a slanted zigzag for the quarter rest. Paths in hundredths of a staff space, y=0 is the line that the sign stands on (SMuFL's origin), in the notation of skb.parse.
Written from the habits of hand-copied music, not after a font.
P: {SMuFL number: (path, pen or None)}          ink(names, par, K) -> {name: shape}, K*100 units to a space"""
import sys,os,struct,zlib,math; sys.path[:0]=['/home/claude/par/fam','/home/claude/w/code']
import numpy as np, shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union
from skb import *
P={}; FINE='H=46 SWAY=5 TRY=4 WEDGE=46 PCT=.60 HMIN=6 CELL=3'
def sign(n,*rec,par=None): P[n]=(' ; '.join(rec),par)
def at(rec,dx=0,dy=0,s=1.,w=1.,sy=None,sx=None):
    """a path moved, made smaller, or turned over (sy=-1)"""
    sy=s if sy is None else sy; sx=s if sx is None else sx; out=[]
    for part in rec.split(';'):
        part=part.strip()
        if not part: continue
        m=re.match(r'\[[^\]]*\]\s*',part); head=m[0] if m else ''; part=part[len(head):]
        if part[0]=='o': v=[float(z) for z in re.findall(NUM,part[1:])]; out.append(head+'o '+' '.join('%.1f,%.1f,%.1f'%(v[i]*sx+dx,v[i+1]*sy+dy,v[i+2]*abs(s)*w) for i in range(0,len(v),3))); continue
        t=[]
        for k in part.split():
            if k=='~': t.append(k); continue
            e='!' if k.endswith('!') else ''; v=[float(z) for z in k.rstrip('!').split(',')]; t.append('%.1f,%.1f,%.2f%s'%(v[0]*sx+dx,v[1]*sy+dy,(v[2] if len(v)>2 else 1.)*w,e))
        out.append(head+' '.join(t))
    return ' ; '.join(out)
import re; from skb import NUM
# ---------------------------------------------------------------- clefs
G='[w1.18] ~ 128,-44 108,12 146,58 204,42 226,-22 194,-86 128,-106 54,-78 14,6 42,110 112,188 176,264 200,350 184,420 150,428 124,372 120,280 140,130 168,-60 182,-170 160,-240 104,-254 62,-222 78,-186'
FC='o 40,-4,24 ; [w1.2] ~ 42,14 32,56 72,94 132,94 184,48 192,-26 160,-108 96,-182 10,-240 ; o 250,50,20 ; o 252,-48,20'
CC='[w1.45] 24,200 22,-202 ; [w.62] 84,200 82,-200 ; [w1.12] ~ 134,126 164,186 220,176 244,116 212,54 150,34 96,2! 152,-34 214,-48 250,-112 226,-176 166,-190 130,-128'
sign(0xE050,G); sign(0xE05C,CC); sign(0xE062,FC)
sign(0xE069,'[w1.55] 24,86 22,-88','[w1.55] 126,88 124,-84')
sign(0xE06A,'[w1.05] 14,172 12,-168','[w1.05] 10,-170 120,-166','[w1.05] 118,-166 120,170','[w1.05] 122,174 12,168')
# ---------------------------------------------------------------- heads, notes, flags
HB='[n c w1.] ~ 20,-20 22,6 52,30 92,33 102,14 78,-16 44,-32 ; [n w1.5] ~ 36,-12 62,-2 90,10 ; [n w1.15] ~ 42,12 66,19 90,23'
HH='[c w1.] ~ 24,-22 22,8 54,34 94,36 106,10 80,-22 48,-36'
HW='[c w1.15] ~ 22,4 48,34 96,38 142,20 148,-8 116,-34 68,-38 34,-24'
sign(0xE0A4,HB); sign(0xE0A3,HH); sign(0xE0A2,HW); sign(0xE0A0,at(HW,38),'[w.6] 14,58 12,-60','[w.6] 230,58 228,-60')
F1='[w.95] ~ 2,2,1.1 20,-54,1.25 62,-112,1.05 98,-176,.9 98,-246,.75 78,-324,.5'; F2='[w.95] ~ 2,-6,1.2 24,48,1.25 78,102,1.15 116,164,1. 116,232,.85 92,312,.5'
F1s='[w.9] ~ 2,2,1.2 22,-40,1.2 66,-80,1.05 98,-124,.95 96,-176,.6'; F2s='[w.9] ~ 2,-6,1.2 24,34,1.2 72,72,1.05 108,116,.95 108,170,.6'
sign(0xE240,F1); sign(0xE241,F2)
for i,n in enumerate(range(2,9)):
    top=0 if n==2 else (n-2)*74; sign(0xE242+2*i,*[at(F1s,0,top-74*j) for j in range(n-1)],at(F1,0,top-74*(n-1),.98,sy=.98*(338+top-74*(n-1))/326)); sign(0xE243+2*i,*[at(F2s,0,-top+74*j) for j in range(n-1)],at(F2,0,-top+74*(n-1),1.,sy=(330-(-top+74*(n-1)))/326))
# ---------------------------------------------------------------- accidentals
FL='[w.62] 10,182 13,-48 ; [w1.] ~ 14,14 44,48 82,36 80,-4 50,-36 13,-54'
NA='[w.6] 10,142 9,-60 ; [w.6] 66,60 68,-142 ; [w1.2] 8,-56 68,-36 ; [w1.2] 8,36 68,56'
SH='[w.5] 28,-134 30,122 ; [w.5] 70,-122 72,140 ; [w1.3] 4,-55 96,-27 ; [w1.3] 4,30 98,57'
ACCP=FINE; sign(0xE260,FL,par=FINE); sign(0xE261,NA,par=FINE); sign(0xE262,SH,par=FINE); sign(0xE263,'[w1.6] 6,-46 94,48','[w.75] 8,46 92,-46',par=FINE); sign(0xE264,FL,at(FL,74,2),par=FINE); sign(0xE266,FL,at(FL,74,2),at(FL,148,-1),par=FINE); sign(0xE265,at(SH,0),'[w1.6] 112,-46 200,48','[w.75] 114,46 198,-46',par=FINE); sign(0xE267,NA,at(FL,94),par=FINE); sign(0xE268,NA,at(SH,98),par=FINE); sign(0xE269,SH,at(SH,106),par=FINE)
# ---------------------------------------------------------------- rests
sign(0xE4E3,'[n w1.1] 2,-13 110,-11','[n w1.1] 112,-36 2,-38','[n w1.] 4,-25 109,-24'); sign(0xE4E4,'[n w1.1] 2,40 110,42','[n w1.1] 112,18 2,16','[n w1.] 4,28 109,30'); sign(0xE4E2,'[n w.95] 13,90 12,10','[n w.95] 36,8 37,92'); sign(0xE4E1,'[n w.95] 13,94 11,-92','[n w.95] 35,-94 36,92'); sign(0xE4E0,'[n w.95] 13,94 11,-92','[n w.95] 35,-94 36,92','[n w.95] 116,93 114,-94','[n w.95] 138,-92 139,94')
sign(0xE4E5,'[n] ~ 24,142,.75 50,112,1.05 82,74,1.05! 58,50,1 36,28,1! 60,-6,1.35 98,-54,1.1! 62,-44,.9 30,-64,1.15 34,-104,.95 72,-144,.5')
for n in range(1,9):
    top={1:.69,2:.73,3:1.71,4:1.72,5:2.75,6:2.78,7:3.77,8:4.79}[n]*100; bot={1:-1.16,2:-2.16,3:-2.15,4:-3.15,5:-3.14,6:-4.15,7:-4.15,8:-4.13}[n]*100; w={1:.99,2:1.28,3:1.46,4:1.69,5:1.94,6:2.18,7:2.42,8:2.69}[n]*100
    x1=w-9; x0=44; y1=top-10; y0=bot+10; X=lambda y:x0+(x1-x0)*(y-y0)/(y1-y0); r=['[w.85] %d,%d %d,%d'%(x1,y1,x0,y0)]
    for j in range(n): y=top-28-100*j; e=X(y+16); r.append('o %d,%d,21 ; [w.7] ~ %d,%d %d,%d %d,%d'%(e-66,y+4,e-64,y-14,e-30,y-13,e-2,y+16))
    sign(0xE4E6+n-1,*r)
# ---------------------------------------------------------------- repeats, holds, breaths
sign(0xE047,'[w1.1] ~ 186,206 164,268 108,286 58,248 78,186 144,134 192,82 172,20 112,-2 48,40','[w.9] 20,-4 212,290','o 40,112,17','o 196,176,17')
sign(0xE048,'[c w1.15] ~ 204,292 120,250 92,146 120,40 202,-4 288,38 316,146 290,248','[w.7] 206,356 203,-66','[w.7] 12,143 398,147')
FE='[w1.1] ~ 10,-2,.8 32,62,1 84,106,1.15 134,114,1.2 186,96,1.1 226,50,.95 238,2,.7'
sign(0xE4C0,FE,'o 124,14,17'); sign(0xE4C1,at(FE,sy=-1),'o 124,-14,17')
sign(0xE4C4,'[w1.] 12,6 128,122! 240,6','o 126,16,16'); sign(0xE4C5,'[w1.] 12,-6 128,-118! 250,-6','o 128,-14,16')
sign(0xE4C6,'[w1.] 12,-2 14,112! 234,116! 236,0','o 124,14,17'); sign(0xE4C7,'[w1.] 12,2 14,-112! 236,-114! 238,2','o 124,-14,17')
sign(0xE4CE,'o 28,74,19 ; [w.9] ~ 42,78 46,44 14,8')
sign(0xE4AC,'[w.7] 6,2 44,92! 88,2',par=FINE); sign(0xE4AD,'[w.7] 6,-2 46,-94! 88,-2',par=FINE)
# ---------------------------------------------------------------- ornaments
sign(0xE567,'[w1.15] ~ 52,30 22,44 14,78 46,104 88,84 128,46 172,22 206,50 194,86 160,92'); 
# ---------------------------------------------------------------- the clef family
D8='[w.62] ~ 60,84 40,94 22,80 32,58 56,38 60,14 38,3 16,14 20,38 50,60 64,80 50,93'; D15='[w.7] ~ 8,72 28,90! 25,4 ; [w.62] 104,92 72,90 ; [w.62] ~ 72,90 68,54 94,58 106,34 90,8 62,6'
PL='[w.6] ~ 24,104 6,70 6,30 26,-4'; PR='[w.6] ~ 4,104 24,70 24,30 6,-4'; up=lambda x,y,w=.9: '[w%.2f] %d,%d %d,%d! %d,%d'%(w,x-26,y-46,x,y,x+27,y-44)
down=lambda x,y,w=.9: '[w%.2f] %d,%d %d,%d! %d,%d'%(w,x-26,y+46,x,y,x+27,y+44)
sign(0xE07D,D8); sign(0xE07E,at(D15,6))
sign(0xE051,G,at(D15,88,-354)); sign(0xE052,G,at(D8,106,-354)); sign(0xE053,G,at(D8,128,438)); sign(0xE054,G,at(D15,92,438)); sign(0xE055,G,at(G,150)); sign(0xE056,G,'[w.7] 334,196 332,36! 262,32','[w.7] 262,-26 332,-30! 334,-196')
sign(0xE057,G,at(D8,112,-362,.92),at(PL,82,-364,.92),at(PR,172,-364,.92))
sign(0xE058,'[w1.18] ~ 128,-44 108,12 146,58 204,42 226,-22 194,-86 128,-106 54,-78 14,6 42,110 112,188 176,264 200,350 184,420 150,428 124,372 120,280 140,130 168,-60 180,-180 172,-262')
sign(0xE059,'[w1.18] ~ 128,-44 108,12 146,58 204,42 226,-22 194,-86 128,-106 54,-78 14,6 42,110 112,188 176,264 204,350 200,432','[w1.18] ~ 106,300 120,240 140,130 168,-60 182,-170 160,-240 104,-254 62,-222 78,-186')
sign(0xE05A,'[w1.18] ~ 128,-44 108,12 146,58 204,42 226,-22 194,-86 128,-106 54,-78 14,6 42,110 112,188 176,264 196,330 176,380','[w1.05] ~ 112,470 120,280 140,130 168,-60 182,-170 160,-240 104,-254 62,-222 78,-186',up(110,480))
sign(0xE05B,'[w1.18] ~ 128,-44 108,12 146,58 204,42 226,-22 194,-86 128,-106 54,-78 14,6 42,110 112,188 176,264 200,350 184,420 150,428 124,372 120,280 140,130 168,-60 184,-276',down(185,-286))
sign(0xE05D,CC,at(D8,130,-306)); sign(0xE05E,CC,'[w.9] 24,196 26,356',up(26,364)); sign(0xE05F,CC,'[w.9] 22,-198 20,-352',down(20,-362))
sign(0xE060,'[w.8] 16,204 14,-206','[w.8] 66,200 64,-204','[w.8] 176,206 174,-202','[w.8] 228,203 226,-206','[n w1.5] 66,58 176,38','[n w1.5] 66,-34 176,-54')
sign(0xE061,'[w.8] 82,222 80,36! 12,31','[w.8] 12,-28 80,-33! 82,-222')
sign(0xE063,FC,at(D15,140,-300)); sign(0xE064,FC,at(D8,160,-300)); sign(0xE065,FC,at(D8,92,112)); sign(0xE066,FC,at(D15,60,108)); sign(0xE067,FC,'[w.8] 118,96 120,252',up(120,262)); sign(0xE068,FC,'[w.8] 118,-150 116,-392',down(116,-402))
sign(0xE06C,'[n w1.2] 4,-20 180,44','[n w1.2] 2,-44 178,18','[w.95] 93,78 90,-78')
sign(0xE073,at(G,248,sx=-1)); sign(0xE074,at(G,248,200,sx=-1,sy=-1)); sign(0xE075,at(CC,276,sx=-1)); sign(0xE076,at(FC,282,sx=-1)); sign(0xE077,at(FC,282,sx=-1,sy=-1))
sign(0xE07A,at(G,s=.65,w=.72)); sign(0xE07B,at(CC,s=.68,w=.76)); sign(0xE07C,at(FC,s=.68,w=.76))
C_='[w1.25] ~ 150,56 128,86 88,94 42,66 20,4 34,-56 82,-92 130,-82 166,-44 ; o 150,52,17'; sign(0xE08A,C_); sign(0xE08B,C_,'[w.75] 96,148 92,-150')
# ---------------------------------------------------------------- whole notes, in text and for the tempo
def note(kind,n,up_,top,bot=None):
    """kind h (open) or q (filled), n flags, stem up or down as far as top"""
    H_=at(HH if kind=='h' else HB,2,0,1.08); x=124 if up_ else 11; r=[H_,('[n w.42]' if n>4 and not up_ else '[w.5]')+' %d,%d %d,%d'%(x,16 if up_ else -16,x+2,top)]
    if n:
        room=abs(top)-(20 if up_ else 40); st=min(76,(room-235)/max(1,n-1)) if n>1 else 0; long_=max(.62,min(.95,(room-st*(n-1))/330))
        for j in range(n):
            y=top-(j*st if up_ else -j*st); f=(F1 if j==n-1 else F1s) if up_ else (F2 if j==n-1 else F2s); s_=long_ if j==n-1 else .9; many=n>4 and not up_; r.append(at(f.replace('[w','[n w') if many else f,x+(8 if many else 2),y,s_,(.62 if n>6 else .7) if many else .9 if n<4 else .8))
    return r
sign(0xE1D0,at(HW,44,0,1.04),'[w.62] 16,66 14,-68','[w.62] 256,66 254,-68'); sign(0xE1D1,'[w.7] 14,74 12,-76','[w.7] 154,74 152,-76','[n w1.2] 14,36 154,40','[n w1.2] 14,-38 154,-34'); sign(0xE1D2,at(HW,2,2,1.08))
TU=[357,357,356,414,492,571,638,712,751]; TD=[-363,-362,-364,-368,-426,-507,-567,-564,-572,-570]; MU_=[276,286,287,373,443,511,573,638,710]; MD=[-276,-289,-294,-360,-433,-506,-575,-562,-570]
sign(0xE1D3,*note('h',0,1,350)); sign(0xE1D4,*note('h',0,0,-356)); sign(0xECA3,*note('h',0,1,274)); sign(0xECA4,*note('h',0,0,-280))
for n in range(9): sign(0xE1D5+2*n,*note('q',n,1,TU[n]-8)); sign(0xE1D6+2*n,*note('q',n,0,TD[n+1]+8)); sign(0xECA5+2*n,*note('q',n,1,MU_[n]-8)); sign(0xECA6+2*n,*note('q',n,0,MD[n]+8))
sign(0xECA0,P[0xE1D0][0]); sign(0xECA1,P[0xE1D1][0]); sign(0xECA2,P[0xE1D2][0])
for c,top,bm in((0xE1F0,275,()),(0xE1F1,351,()),(0xE1F2,275,(250,)),(0xE1F3,351,(326,)),(0xE1F4,275,(250,176)),(0xE1F5,351,(326,251)),(0xE1F6,351,(326,251,176))):      # notes inside a line of text; their beams run on in the next sign
    sign(c,at(HB,-1,0,1.17),'[w.5] 131,16 131,%d'%(top-4),*[r for y in bm for r in('[n w1.1] -26,%d 130,%d'%(y+12,y+13),'[n w1.1] 129,%d -25,%d'%(y-13,y-12))])
sm=lambda r,s=.62: [at(q,0,0,s,.84) for q in r]; sign(0xE562,*sm(note('q',1,1,340))); sign(0xE563,*sm(note('q',1,0,-340))); sign(0xE560,*sm(note('q',1,1,340)),'[w.5] 6,92 142,182'); sign(0xE561,*sm(note('q',1,0,-340)),'[w.5] -26,-88 76,-176')
# ---------------------------------------------------------------- the rest of holds, rests, repeats, ornaments, bows
sign(0xE049,'[w1.1] 78,316 76,-12! 270,-15! 273,314! 80,318','[w.65] 177,362 174,-72','[w.65] 8,147 345,151')
sign(0xE4C2,'[w.8] 8,4 150,158! 296,6','[w.7] 56,4 150,98! 248,6','o 150,18,15'); sign(0xE4C3,'[w.8] 8,-4 150,-188! 302,-6','[w.7] 58,-4 150,-118! 250,-6','o 150,-20,15'); sign(0xE4C8,'[w.8] 9,-2 11,152! 285,155! 287,0','[w.7] 54,2 56,98! 240,101! 242,2','o 148,20,16'); sign(0xE4C9,'[w.8] 9,2 11,-152! 285,-155! 287,0','[w.7] 54,-2 56,-98! 240,-101! 242,-2','o 148,-20,16')
sign(0xE4CF,'[w1.1] 10,60 66,8! 210,198'); sign(0xE4D2,'[n w1.7] 10,8 120,204','[n w1.7] 134,8 246,206')
sign(0xE4F2,'o 80,44,20','[w.8] 12,60 56,-104','[w.7] ~ 12,58 38,28 74,26 84,42')
SL='[n a100 w1.5 s1 e1] ~ 14,-88,.7 106,8,1.1 198,98,.8 ; [n a100 w.9 s1 e1] ~ 30,-80 106,0 188,84'; dot2='o 42,54,20','o 172,-46,20'
sign(0xE500,SL,*dot2); sign(0xE501,SL,at(SL,92),dot2[0],at(dot2[1],92)); sign(0xE502,SL,at(SL,92),at(SL,184),at(SL,276),dot2[0],at(dot2[1],276)); sign(0xE504,SL); sign(0xE503,'o 27,52,26'); sign(0xE505,'o 27,-48,26')
Z3='[w1.15] 6,18 74,88! 108,16! 182,90! 218,16! 292,84'; sign(0xE56C,Z3); sign(0xE56D,Z3,'[w.7] 148,130 145,-38'); sign(0xE56E,'[w1.15] 6,18 74,88! 108,16! 182,90! 218,16! 292,90! 326,16! 388,80')
sign(0xE569,P[0xE567][0],'[w.65] 97,124 94,-44'); sign(0xE581,'o 26,72,17 ; [w.8] ~ 40,76 42,42 12,6')
sign(0xE610,'[w.7] 12,-4 13,118','[n w1.3] 6,112 128,115','[n w1.3] 127,92 7,89','[w.7] 122,118 120,-4'); sign(0xE611,'[w.7] 12,130 13,8','[n w1.3] 6,16 128,13','[n w1.3] 127,36 7,39','[w.7] 122,8 120,130')
# ---------------------------------------------------------------- only in the main file: rests with their line, the heavy brace and bracket, the star that lifts the pedal
ST=' ; '.join('[w.66] %.0f,%.0f %.0f,%.0f'%(90+70*math.cos(a),90+70*math.sin(a),90-68*math.cos(a+.06),90-70*math.sin(a+.06)) for a in(1.45,.72,-.05,2.28))
sign(0xE655,ST,*['o %.0f,%.0f,13'%(90+84*math.cos(a),90+84*math.sin(a)) for a in(1.45,.72,-.05,2.28,1.45+math.pi,.72+math.pi,-.05+math.pi,2.28+math.pi)],par=FINE)
sign('multirest','[w.75] 8,112 6,-110','[w.75] 398,110 400,-108','[n w1.2] 8,34 396,38','[n w1.2] 396,10 8,6','[n w1.2] 8,-22 396,-26'); sign('breverest','[w.6] 2,108 272,110','[w.6] 2,-4 272,-2','[n w1.] 98,102 97,4','[n w1.] 128,4 129,104','[n w1.] 160,102 159,4','[n w1.] 184,4 185,104')
sign('wholerest','[w.62] 2,4 272,7','[n w1.2] 82,-20 192,-17','[n w1.2] 192,-40 82,-42','[n w1.] 84,-31 190,-29'); sign('halfrest','[w.62] 2,-4 272,-1','[n w1.2] 82,18 192,21','[n w1.2] 192,42 82,40','[n w1.] 84,29 190,31'); sign(0xE4F4,P[0xE4E3][0],'[w.58] -45,2 157,5'); sign(0xE4F5,P[0xE4E4][0],'[w.58] -45,-4 157,-1'); sign(0xE4F3,'[w.58] 2,99 142,102','[w.58] 2,-2 142,1','[n w.95] 58,96 57,6','[n w.95] 84,6 85,98','[n w.9] 71,94 70,8')
sign('brace','[w.95] ~ 84,408,.6 44,368,.95 40,312,1.15 56,258,1. 44,218,.8 8,204,.5! 44,190,.8 56,150,1. 40,94,1.15 44,38,.95 84,-2,.6'); sign('bracket','[n w1.2] 22,8 24,400','[w1.] ~ 24,398 60,412 104,452','[w1.] ~ 22,10 60,-6 104,-46')
sign('sharpup',SH,'[w.55] 68,130 69,186',up(69,196,.6),par=FINE); sign('sharpdown',SH,'[w.55] 32,-124 31,-184',down(31,-194,.6),par=FINE)
DI='[w.95] 8,2 46,44! 86,0! 46,-44! 8,2'; DB='[n w1.05] 14,4 50,-36','[n w1.05] 32,24 68,-16','[n w1.05] 48,42 86,2'
sign('minima',DI,'[w.62] 48,46 50,350'); sign('minimablack',*DB,'[w.62] 48,46 50,350'); sign('semiminima',DI,'[w.62] 48,46 50,350',at(F1,52,346,.62,.95)); sign('semiminimablack',*DB,'[w.62] 48,46 50,350',at(F1,52,346,.62,.95)); sign('fusa',DI,'[w.62] 48,46 50,350',at(F1s,52,348,.75,.9),at(F1,52,276,.6,.95)); sign('fusablack',*DB,'[w.62] 48,46 50,350',at(F1s,52,348,.75,.9),at(F1,52,276,.6,.95)); sign('semibrevis',DI); sign('semibrevisblack',*DB)
K_=2.5
def strokes(n,K=K_): return [q.map(lambda x,y:(x*K,y*K)) if q.kind!=DOT else S([(x*K,y*K,r*K) for x,y,r in q.p],DOT,fl=q.fl) for q in parse(P[n][0] if n in P else n)]
PAR='H=54 SWAY=6 TRY=4'
def job(a):
    import fhink; tag,recs,par=a; m,b=fhink.ink((tag,recs,par)); p=f'/tmp/fh/{tag}.one'; open(p,'wb').write(b'OUB1'+struct.pack('<I',m)+b); G_=dict(read_oub(p)); os.remove(p); return G_
def shape(g):
    """an outline with curves -> polygon"""
    out=[]; a=0; X,Y,on=[np.asarray(v) for v in(g.x,g.y,g.on)]
    for e in g.ends:
        e=int(e); q=[(float(x),float(y),int(o)&1) for x,y,o in zip(X[a:e+1],Y[a:e+1],on[a:e+1])]; a=e+1
        if len(q)<3: continue
        z=[]; n=len(q)
        for i in range(n):
            x,y,o=q[i]; x2,y2,o2=q[(i+1)%n]; z.append((x,y,o))
            if not o and not o2: z.append(((x+x2)/2,(y+y2)/2,1))
        k=next(i for i,p in enumerate(z) if p[2]); z=z[k:]+z[:k]; r=[z[0][:2]]; i=1; m=len(z)
        while i<m:
            if z[i][2]: r.append(z[i][:2]); i+=1
            else:
                (x0,y0),(x1,y1,_),(x2,y2,_)=r[-1],z[i],z[(i+1)%m]; r+=[((1-t)**2*x0+2*t*(1-t)*x1+t*t*x2,(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2) for t in(.25,.5,.75,1)]; i+=2
        s=sum(a_[0]*b_[1]-b_[0]*a_[1] for a_,b_ in zip(r,r[1:]+r[:1]))
        if abs(s)>20: out.append((Polygon(r).buffer(0),s<0))
    ink=unary_union([p for p,o in out if o]); holes=[p for p,o in out if not o]; return ink.difference(unary_union(holes)) if holes else ink
def ink(names,par=None,K=K_,seed=0):
    from multiprocessing import Pool
    J={}
    for i,n in enumerate(names): J.setdefault(par or (P[n][1] if n in P else None) or PAR,[]).append(pack(i,strokes(n,K),1000,1.,seed=(zlib.crc32(str(n).encode())+seed*7)&0xffff))
    jobs=[(f'mh{os.getpid()}_{j}_{i}',r[i:i+12],p) for j,(p,r) in enumerate(J.items()) for i in range(0,len(r),12)]; out={}; os.makedirs('/tmp/fh',exist_ok=True)
    if not jobs: return out
    with Pool(min(4,len(jobs))) as p:
        for G_ in p.imap_unordered(job,jobs):
            for i,g in G_.items(): out[names[i]]=shape(g)
    return out

