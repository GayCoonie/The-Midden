"""pics.py CHART.pdf LIST.csv OUT.npz - makes a black and white picture of every character printed in the chart, 0.4 pixels to the unit (1000 units = the size of the letter).
The chart's labels and names are left out by their size, so only the characters themselves are drawn. Nothing but these pictures goes into the tracing."""
import sys,csv,re,pymupdf,numpy as np
from multiprocessing import Pool
PDF,LIST,OUT=sys.argv[1:4]; K=.4; U=8.64/1000; Z=K/U
rows=list(csv.DictReader(open(LIST)))
def clean(s):
    """takes out every text that is not printed at 8.64 points"""
    out=[]; st=[None]; hold=b''
    for l in s.split(b'\n'):
        t=l.strip()
        if t==b'q': st.append(st[-1])
        elif t==b'Q' and len(st)>1: st.pop()
        elif t.endswith(b' cm'): st[-1]=float(t.split()[0])
        elif t.endswith((b'TJ',b'Tj')) and not(st[-1] and abs(st[-1]-.035156)<1e-4): continue
        out.append(l)
    return b'\n'.join(out)
def page(pn):
    d=pymupdf.open(PDF); p=d[pn-1]; xs=p.get_contents(); body=clean(p.read_contents()); d.update_stream(xs[0],body)
    for x in xs[1:]: d.update_stream(x,b' ')
    p=d[pn-1]; out=[]
    for r in rows:
        if int(r['page'])!=pn: continue
        # the character stands between the code and the name; the name starts 21 points right of x-?; the base line is about 7.7 points below the top of the label
        x0=float(r['x'])-15+14; base=float(r['y'])+7.6; k=pymupdf.Rect(x0,base-1150*U,x0+24,base+500*U); pm=p.get_pixmap(matrix=pymupdf.Matrix(Z,Z),clip=k,colorspace=pymupdf.csRGB); a=np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.stride)[:,:pm.width*3].reshape(pm.height,pm.width,3)
        out.append((r['codepoint'],a.min(2).astype(np.uint8),a))
    return pn,out
def pack(pn):
    pn,o=page(pn); R=[]
    for c,g,a in o:
        lo=int(g.min()); m=g<(lo+255)/2 if lo<200 else np.zeros_like(g,bool); sat=int((a.max(2).astype(int)-a.min(2))[m].max()) if m.any() else 0; R.append((c,g.shape,np.packbits(m),lo,sat))
    return pn,R
if __name__=='__main__':
    P=sorted({int(r['page']) for r in rows}); D={}; info={}
    with Pool(4) as q:
        for pn,R in q.imap_unordered(pack,P):
            for c,sh,b,lo,sat in R:
                k=f'{pn}_{c}'; D[k]=b; info[k]=(*sh,lo,sat)
    np.savez_compressed(OUT,**D,keys=np.array(list(info)),info=np.array(list(info.values()))); print(len(D),'pictures; empty',sum(1 for k,v in info.items() if v[2]>=200),'coloured',sum(1 for v in info.values() if v[3]>60))
