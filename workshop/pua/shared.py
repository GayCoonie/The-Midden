"""shared.py - writes letters.json: one entry for every character that letters.py and pona.py draw, with what a font needs besides the line."""
import json,letters as L,pona
STAFF={*range(0xE770,0xE778),0xE77F}; LOOSE=set(range(0xEB40,0xEB60)); D={}
def middle(c):
    if 0xE000<=c<=0xE01F: i=c-0xE000; dbl=(i//4 in(1,3,4)) if i<24 else i>27; side=1 if i%4<2 else -1; return side*(290 if dbl else 165)
    return {0xE029:-165,0xE031:165,0xE035:-150,0xE036:-155,0xE037:-165,0xE038:-165,0xE03A:300,0xE03B:165,0xE03C:140,0xE078:165,0xE079:290}.get(c)
for c in sorted(L.C):
    e={'path':L.C[c]}
    if c in pona.C:
        if c in pona.MARK: e['kind']='sits on the sign before it, zero width'
        elif c in pona.WIDE: e.update(kind='frame end',width=pona.WIDE[c])
        else: e.update(kind='square',width=pona.ADV)
    elif c in L.MARK: e.update(kind='mark',side=L.MARK[c])
    else:
        e['kind']='letter'
        if c in STAFF: e['margin']='none, overlaps its neighbour a little so that the staff runs on'
        elif c in LOOSE: e['margin']='wide'
        elif c==0xE058: e['margin']='narrow on the left'
        if middle(c) is not None: e['marks_at_x']=middle(c)
    D['%04X'%c]=e
for c in pona.EMPTY: D['%04X'%c]={'path':'','kind':'invisible, zero width'}
json.dump(D,open('letters.json','w'),indent=0,ensure_ascii=False); print(len(D))
