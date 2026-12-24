"""flagkit.py - flags: a shape, and fields of colour in it with a thin line where two colours meet"""
from kit import *
SQ=[(10,10),(90,10),(90,90),(10,90)]; TR=[(3,18),(98,50),(3,82)]; TZ=[(3,16),(97,32),(97,68),(3,84)]; SW=[(10,10),(90,10),(74,50),(90,90),(10,90)]; ST=[(18,26),(84,50),(18,74)]; FL=[(10,10),(84,23),(76,50),(84,77),(10,90)]; OB=[(2,18),(98,18),(98,82),(2,82)]
LW=2.4
def flag(sh,*body,w=4.6):
    r=Polygon(sh); return [*clip(scene(list(body)),r),*scene(f'k{w} p '+' '.join(f'{x} {y}' for x,y in sh))]
def V(cols,x0=10,x1=90,y0=0,y1=100,ws=None):
    ws=ws or [1]*len(cols); s=sum(ws); o=[]; x=x0
    for i,(c,w) in enumerate(zip(cols,ws)):
        W=(x1-x0)*w/s; o.append(f'{c} R {x:.2f} {y0} {W+.05:.2f} {y1-y0}'); 
        if i and {cols[i-1],c}!={'w','k'} : o.append(f'k{LW} l {x:.2f} {y0} {x:.2f} {y1}')
        x+=W
    return ';'.join(o)
def H(cols,y0=10,y1=90,x0=0,x1=100,ws=None):
    ws=ws or [1]*len(cols); s=sum(ws); o=[]; y=y0
    for i,(c,w) in enumerate(zip(cols,ws)):
        W=(y1-y0)*w/s; o.append(f'{c} R {x0} {y:.2f} {x1-x0} {W+.05:.2f}')
        if i and {cols[i-1],c}!={'w','k'}: o.append(f'k{LW} l {x0} {y:.2f} {x1} {y:.2f}')
        y+=W
    return ';'.join(o)
def checks(a,b,nx,ny,x0=10,x1=90,y0=10,y1=90):
    """the first field has colour a; only the darker fields are drawn, so that the light ones stay clear"""
    o=[]
    for i in range(nx):
        for j in range(ny):
            c=a if (i+j)%2==0 else b; X,Y=x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny; W,Hh=(x1-x0)/nx,(y1-y0)/ny; o.append(f'{c} R {X:.2f} {Y:.2f} {W:.2f} {Hh:.2f}')
    if 'k' not in(a,b): o+=[f'k{LW} l {x0+(x1-x0)*i/nx:.2f} {y0} {x0+(x1-x0)*i/nx:.2f} {y1}' for i in range(1,nx)]+[f'k{LW} l {x0} {y0+(y1-y0)*j/ny:.2f} {x1} {y0+(y1-y0)*j/ny:.2f}' for j in range(1,ny)]
    return ';'.join(o)
def cross(c,x,y,w,x0=0,x1=100,y0=0,y1=100,wv=None):
    h=w/2; v=(wv or w)/2; k=f'k{LW}' if c not in 'k' else ''; return f'{c}{k} p {x-v} {y0} {x+v} {y0} {x+v} {y-h} {x1} {y-h} {x1} {y+h} {x+v} {y+h} {x+v} {y1} {x-v} {y1} {x-v} {y+h} {x0} {y+h} {x0} {y-h} {x-v} {y-h}'
def salt(c,w,x0=10,x1=90,y0=10,y1=90,line=True):
    """a diagonal cross"""
    g=unary_union([LineString([(x0-20,y0-20*(y1-y0)/(x1-x0)),(x1+20,y1+20*(y1-y0)/(x1-x0))]).buffer(w/2),LineString([(x0-20,y1+20*(y1-y0)/(x1-x0)),(x1+20,y0-20*(y1-y0)/(x1-x0))]).buffer(w/2)]); s=shape(g,c); return [s]+([Item('L',[r],True,'k',LW) for r in s.pts] if line and c!='k' else [])
def bend(c,x0,y0,x1,y1,w,line=True):
    g=LineString([(x0,y0),(x1,y1)]).buffer(w/2,cap_style='flat'); s=shape(g,c); return [s]+([Item('L',[s.pts[0]],True,'k',LW)] if line and c!='k' else [])
