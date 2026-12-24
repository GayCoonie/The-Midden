"""jpics.py - pictures of single characters out of the printed table in the Junicode manual (a page picture, never the font): pics[c] = black and white picture, .4 pixels to the unit, base line at row 460"""
import subprocess,re,os,pickle,numpy as np
from PIL import Image
PDF='/tmp/apt/j/usr/share/doc/texlive-doc/fonts/junicode/JunicodeManual.pdf'; K=.4; BASE=460
def rows():
    """codepoint row -> page, x of column 0, base line, in points"""
    import xml.etree.ElementTree as ET
    R={}
    for p in range(106,115):
        t=subprocess.run(['pdftotext','-bbox','-f',str(p),'-l',str(p),PDF,'-'],capture_output=True,text=True).stdout; W=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',t)]
        for x0,y0,x1,y1,w in W:
            m=re.match(r'U\+([0-9A-F]{3,5})0$',w)
            if m: R[int(m[1],16)]=(p,x0,y0,y1)
    return R
def page(p,dpi):
    f=f'/tmp/sch/p{p}-{dpi}.png'
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(p),'-l',str(p),'-gray','-png','-singlefile',PDF,f[:-4]],check=True)
    return f
if __name__=='__main__':
    R=rows(); print(len(R),{hex(k):v for k,v in list(R.items())[:3]},R.get(0xF2F))
DPI=2520; PT=DPI/72
def picture(c):
    """one character, cleaned of its neighbours"""
    import cv2
    p,x0,y0,y1=ROWS[c>>4]; x=x0+72.05+17.63*(c&15); b=y1-1.9; f=f'/tmp/sch/q{os.getpid()}'
    subprocess.run(['pdftoppm','-r',str(DPI),'-f',str(p),'-l',str(p),'-gray','-png','-singlefile','-x',str(round((x-16)*PT)),'-y',str(round(b*PT)-BASE),'-W',str(round(32*PT)),'-H','700',PDF,f],check=True); m=np.array(Image.open(f+'.png').convert('L'))<128
    n,L,st,ce=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); mid=16*PT; keep=[i for i in range(1,n) if st[i][4]>40 and st[i][0]<mid+4.5*PT and st[i][0]+st[i][2]>mid-4.5*PT and not(st[i][1]<=1 or st[i][1]+st[i][3]>=699)]
    m=np.isin(L,keep); xs=np.nonzero(m.any(0))[0]
    return m[:,max(0,xs[0]-20):xs[-1]+21] if len(xs) else m
ROWS=rows()
