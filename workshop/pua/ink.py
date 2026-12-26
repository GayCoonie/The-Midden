"""ink.py - inks the private-use pen paths with both brushes and lays out proof sheets. Usage: python3 ink.py OUT.png FIRST LAST [cols]"""
import sys,re,os; sys.path.insert(0,__import__('os').environ.get('WS','/home/claude/w')+'/code'); sys.path.insert(0,'/home/claude/w/pua')
from skb import *
import letters as L
PR=dict(re.findall(r'^(\w+)="([^"]*)"',open(__import__('os').environ.get('WS','/home/claude/w')+'/code/params.sh').read(),re.M))
SX={'W':1.0,'R':1.12}; HAND=os.environ.get('HAND','')      # goth or insular
if HAND: import hands
NOHAND={*range(0xE770,0xE780),*range(0xF1990,0xF19A0),0xED3A}      # signs that meet end to end
def ink(st,cs,cls='SCR'):
    recs=[]
    for c in cs:
        q=parse(L.mv(L.C[c],lambda x,y:(x*SX[st],y)))
        if HAND and c not in NOHAND: q=hands.take(HAND,q,c,c=c)[0]
        recs.append(pack(c,q,1000))
    return run(st,recs,PR[cls+st]+' AXIS=0',f'/tmp/pk{st}{HAND}{cs[0]:x}')
if __name__=='__main__':
    import cairocffi as cairo
    a,b=int(sys.argv[2],16),int(sys.argv[3],16); cols=int(sys.argv[4]) if len(sys.argv)>4 else 14; cs=[c for c in sorted(L.C) if a<=c<=b]; W=ink('W',cs); R=ink('R',cs)
    cw,ch=1980//cols,330; rows=-(-len(cs)//cols); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,cw*cols,ch*rows); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for i,c in enumerate(cs):
        X=i%cols*cw; Y=i//cols*ch; cr.set_source_rgb(.8,.8,.8); cr.rectangle(X,Y,cw,ch); cr.set_line_width(1); cr.stroke(); cr.set_source_rgb(.7,0,0); cr.move_to(X+3,Y+11); cr.set_font_size(11); cr.show_text('%04X'%c)
        for g,dy in ((W[c],118),(R[c],272)):
            s=.125; cr.set_source_rgb(.85,.85,1); cr.move_to(X,Y+dy); cr.line_to(X+cw,Y+dy); cr.stroke(); cr.set_source_rgb(0,0,0); m=(int(g.x.min())+int(g.x.max()))/2; cpath(cr,g,X+cw/2-m*s,Y+dy,s); cr.fill()
    sf.write_to_png(sys.argv[1]); print(len(cs),sf.get_width(),sf.get_height())
