"""lab.py - tries pens and pen paths on some letters, before anything is built.
sheet(out, rows, size): rows = [(label, HAND, chars, {number: record}|None, pen settings)]; each row shows the letters as that hand would write them"""
import sys,os,re,pickle,struct; sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua','/home/claude/w/pua/newlines']; os.chdir('/home/claude/w/code')
from skb import *; from store import unpack; from outl import read_skb; import own,hands
from multiprocessing import Pool
WHERE=pickle.load(open('/home/claude/w/out/where.pkl','rb')); _S={}
WSS={'goth':'/home/claude/goth','insular':'/home/claude/ins','ring':'/home/claude/w'}
def PEN(h): return dict(re.findall(r'^(\w+)="([^"]*)"',open(WSS[h]+'/code/params.sh').read(),re.M))
def base(s):
    if s not in _S: _S[s]=read_skb(f'/home/claude/w/out/sk_{s}.skb')
    return _S[s]
def given(h,k,rec,c,turn=None):
    if h=='ring': return rec
    adv,ss=unpack(rec); hs=struct.unpack_from('<f',rec,8)[0]; n,how=hands.take(h,ss,k,own.scr(c) in own.JOINED,c,sc=own.scr(c))
    if turn is not None:
        for q in n: q.ang=turn if q.ang>900 else q.ang
    return rec if how in('keep','old') and turn is None else pack(k,n,adv,hs)
def ink(h,chars,new=None,pen=None,tag='x'):
    """{char: outline}"""
    by={}; out={}; new=new or {}
    for c in chars:
        s,k=WHERE[ord(c)]; by.setdefault(s,[]).append((c,k))
    for s,L in by.items():
        P=PEN(h)
        from importlib import import_module
        cl={'liv':'SCR','his':'HIS'}.get(s,'SCR'); st='R' if h=='ring' else 'W'; par=pen or P[cl+st]
        recs=[given(h,k,new.get((s,k),base(s)[k]),ord(c)) for c,k in L]
        r=run(st,recs,par+' AXIS=0',f'/tmp/lab_{h}{tag}{s}'); out.update({c:r[k] for c,k in L})
    return out
def sheet(out,rows,size=80,width=1900):
    import cairocffi as cairo
    s=size/1000; h=round(size*1.75); T=[]
    for i,(lab,hand,chars,new,pen) in enumerate(rows): T.append((lab,chars,ink(hand,chars,new,pen,str(i))))
    H=sum(h for _ in T); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,width,H); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for i,(lab,chars,G) in enumerate(T):
        y=i*h+size*1.15; x=70; cr.set_source_rgb(.7,0,0); cr.set_font_size(11); cr.move_to(2,y-size*.3); cr.show_text(lab); cr.set_source_rgb(0,0,0)
        for c in chars:
            g=G[c]
            if not len(g.x): continue
            a,b=int(g.x.min()),int(g.x.max()); cpath(cr,g,x-a*s,y,s); cr.fill(); x+=(b-a)*s+size*.14
            if x>width-size: break
    sf.write_to_png(out); print(width,H)
