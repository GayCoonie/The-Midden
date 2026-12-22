"""hancheck.py - is every Han character complete? Compares the pen path of each with three witnesses that my drawings did not come from, or not in this form:
 1. Unifont's bitmap, where it has one; 2. GlyphWiki's own regional forms of the same character; 3. the parts that Yi Bai's IDS table (MIT licence, data/ids_lv0.txt) says it is built from.
Writes the doubtful ones to out/hancheck.json, worst first."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,json,re,pickle,time,statistics as st
import numpy as np
from collections import defaultdict,Counter
from ucd import *; from kage import Dic
t0=time.time(); D=Dic(); O='/home/claude/w/out/'
HAN=[c for c in GRAPHIC if (0x3400<=c<=0x4dbf) or (0x4e00<=c<=0x9fff) or (0x20000<=c<0x2f800) or (0x30000<=c<=0x3347f) or (0xf900<=c<=0xfaff and 'CJK' in NAME[c]) or (0x2f800<=c<=0x2fa1f)]
HAN=sorted(set(HAN))
if len(sys.argv)>2: HAN=[c for c in HAN if int(sys.argv[1],16)<=c<=int(sys.argv[2],16)]    # only a part of them: hancheck.py 30000 323AF
def raw(n): return [v for v in D.get(n) if v[0]!=0]
cnt={}; 
for c in HAN: cnt[c]=len(raw('u%04x'%c))
print('Han',len(HAN),round(time.time()-t0),flush=True)
# --- 2: regional forms
reg={}
suf=['-g','-t','-j','-k','-v','-h','-kp','-u','-us','-m','-i','-jv','-gv','-tv','-jn','-s','-uk']
for c in HAN:
    n='u%04x'%c; o=[len(raw(n+s)) for s in suf if n+s in D.d]
    if o: reg[c]=o
# --- 3: parts
ids={}
for l in open('/home/claude/w/data/ids_lv0.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<2 or len(p[0])!=1: continue
    alts=[a for f in p[1:3] for a in f.split(';') if a]; ids[ord(p[0])]=alts
def han(c): return 0x2e80<=c<0x2fe0 or 0x31c0<=c<0x31f0 or 0x3400<=c<0xa000 or 0xf900<=c<0xfb00 or 0x20000<=c<0x40000
def parts(a):
    a=re.sub(r'\([^)]*\)|\[[^\]]*\]|#','',a); a=re.sub(r'\{[^}]*\}','\x01',a); o=[ord(ch) for ch in a if han(ord(ch)) or ch=='\x01']; return o
extra={}
def n_of(c):
    if c in cnt: return cnt[c]
    if c not in extra: extra[c]=len(raw('u%04x'%c))
    return extra[c]
pred={}
for c in HAN:
    if c not in ids: continue
    o=[]
    for a in ids[c]:
        p=parts(a)
        if len(p)<2 or 1 in p or c in p: continue
        o.append(sum(n_of(x) for x in p))
    if o: pred[c]=o
print('regional forms for',len(reg),'| parts for',len(pred),round(time.time()-t0),flush=True)
# --- 1: Unifont
U=json.load(open('/home/claude/w/data/unifont.json'))
def bits(c):
    h=U.get(str(c))
    if not h: return None
    w=len(h)*4//16; a=np.array([[int(b) for b in bin(int(h[i*w//4:(i+1)*w//4],16))[2:].zfill(w)] for i in range(16)],np.uint8); return a
def pts(r):
    o=[]
    for v in r:
        k={1:2,2:3,3:3,4:3}.get(int(v[0])%100,4); p=np.array([(v[3+2*i],v[4+2*i]) for i in range(k)],float)
        if int(v[0])%100==2: t=np.linspace(0,1,9)[:,None]; q=(1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
        elif k==4: t=np.linspace(0,1,9)[:,None]; q=(1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
        else: q=p
        for a,b in zip(q[:-1],q[1:]):
            n=max(1,int(np.hypot(*(b-a))/6)); s=np.linspace(0,1,n+1)[:,None]; o.append(a+(b-a)*s)
    return np.concatenate(o)
def nrm(P):
    lo=np.percentile(P,1,axis=0); hi=np.percentile(P,99,axis=0); d=np.maximum(hi-lo,1); m=d.max(); d=np.where(d<.35*m,m,d); return (P-lo)/d
far={}
for c in HAN:
    b=bits(c)
    if b is None or not cnt[c]: continue
    ys,xs=np.nonzero(b); B=nrm(np.stack([xs,ys],1).astype(float)); A=nrm(pts(raw('u%04x'%c)))
    d=np.sqrt(((A[:,None]-B[None])**2).sum(2)); a1=d.min(1); b1=d.min(0); far[c]=(float(a1.mean()+b1.mean()),float(max(np.percentile(a1,97),np.percentile(b1,97))))
print('compared with Unifont',len(far),round(time.time()-t0),flush=True)
out=[]
for c in HAN:
    n=cnt[c]; w=[]
    if c in reg:
        m=min(reg[c],key=lambda x:abs(x-n)); e=abs(m-n)
        if e>=2 and e>.12*n: w.append(('regional',e/max(n,m),sorted(reg[c])))
    if c in pred:
        m=min(pred[c],key=lambda x:abs(x-n)); e=abs(m-n)
        if e>=4 and e>.22*max(n,m): w.append(('parts',e/max(n,m),sorted(pred[c])))
    if c in far and (far[c][0]>.115 or far[c][1]>.19): w.append(('unifont',far[c][0]*3,round(far[c][1],3)))
    if n<1: w.append(('empty',9,0))
    if w: out.append((max(x[1] for x in w),c,n,w))
out.sort(reverse=True); json.dump(out,open(O+('hancheck.json' if len(sys.argv)<3 else 'hancheck_%s.json'%sys.argv[1]),'w')); pickle.dump((cnt,reg,pred,far),open('/tmp/hanqa%s.pkl'%(sys.argv[1] if len(sys.argv)>2 else ''),'wb'))
print('doubtful',len(out),Counter(k[0] for o in out for k in o[3]),'no witness at all',sum(1 for c in HAN if c not in reg and c not in pred and c not in far),round(time.time()-t0))
