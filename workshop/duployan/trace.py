"""trace.py - finds the pen path of every letter form that program.py drew, the way build_scripts.py does it for the other scripts, and paints along it with the brush and the tail. Writes out/sk_Shorthand.skb and out/W_Shorthand.oub, R_Shorthand.oub"""
import sys,re,os,time,json,shutil,struct,subprocess; from concurrent.futures import ThreadPoolExecutor as Pool; C='/home/claude/w/code'; sys.path.insert(0,C); os.chdir(C)
from outl import *; from skb import S,pack; from store import unpack; import uharfbuzz as hb; O='/home/claude/w/out/'; t=time.time(); F=O+'sub/Shorthand.ttf'
FAT='R=20'      # the edge of the nib. A thick stroke that runs along the nib would come out nearly as thin as a thin one, and in this script thick and thin are different letters
def join(p,q):
    a,b=open(p,'rb').read(),open(q,'rb').read(); open(p,'wb').write(a[:4]+struct.pack('<I',struct.unpack_from('<I',a,4)[0]+struct.unpack_from('<I',b,4)[0])+a[8:]+b[8:]); os.remove(q)
def whole():
    """37 letters are put together only while text is set, a TH from a T and a dot. A program that doesn't do that asks for the letter itself, so its path is made here from the parts, where HarfBuzz puts them"""
    p=O+'sk_Shorthand.skb'; sk=read_skb(p); k=hb.Font(hb.Face(hb.Blob.from_file_path(F))); n=0
    for c,g in sorted(f.getBestCmap().items()):
        i=f.getGlyphID(g)
        if i in sk or not 0x1bc00<=c<0x1bca0: continue
        b=hb.Buffer(); b.add_str(chr(c)); b.guess_segment_properties(); hb.shape(k,b); x=y=0; ss=[]
        for a,q in zip(b.glyph_infos,b.glyph_positions):
            if a.codepoint in sk: dx,dy=x+q.x_offset,y+q.y_offset; ss+=[S([(u+dx,v+dy,w) for u,v,w in z.p],z.kind,z.st,z.en,z.fl,z.ang) for z in unpack(sk[a.codepoint])[1]]
            x+=q.x_advance; y+=q.y_advance
        if ss: sk[i]=pack(i,ss,x); n+=1
    write_skb(p,[sk[i] for i in sorted(sk)]); print('put together',n)
def ink(st):
    sk=read_skb(O+'sk_Shorthand.skb'); P=dict(re.findall(r'^(\w+)="([^"]*)"',open('params.sh').read(),re.M))['SYM'+st]+' AXIS=0'; fat={i for i in sk if st=='W' and '_u1BC9D' in o[i]}; out=O+f'{st}_Shorthand.oub'
    for ids,p,q in (([i for i in sk if i not in fat],P,out),(sorted(fat),P+' '+FAT,out+'2')):
        if ids: write_skb(q+'.skb',[sk[i] for i in ids]); subprocess.run(['./brush',st,q+'.skb',q]+p.split(),check=True); os.remove(q+'.skb')
    if fat: join(out,out+'2')
    return st,len(sk),len(fat)
shutil.copy2(O+'duployan/plain.otf',F); f=TTFont(F); gs=f.getGlyphSet(); o=f.getGlyphOrder(); rr=json.load(open('../data/usual_width.json'))['Shorthand']['rref']; R=[packpoly(i,p,gs[g].width,rr,0) for i,g in enumerate(o) for p in [polys(gs,g)] if p]
write_skb(O+'raw_Shorthand.skb',R); subprocess.run(['./skel',O+'raw_Shorthand.skb',O+'sk_Shorthand.skb'],check=True); p=O+'premend/sk_Shorthand.skb'; os.path.exists(p) and os.remove(p); print('traced',len(R),'of',len(o),round(time.time()-t,1),flush=True)
subprocess.run([sys.executable,'mendall.py','Shorthand'],check=True); whole()
with Pool(2) as P: print('inked',*P.map(ink,'WR'),round(time.time()-t,1))
