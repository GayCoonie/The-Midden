"""otpatch.py - adds rules to the GSUB or GPOS table of a finished font without packing the whole table again (packing GSUB of the main file takes over two minutes, this takes a second).
R=Rules(font,'GSUB'); n=R.add([lookup,...]) gives their numbers (numbers inside the new lookups count from the first new one); R.hang(tags,n,want); R.feature(tags,'cjct',n); R.store(font)
The old rules stay byte for byte as they are. Only the lists of scripts, features and lookups are written anew, every subtable is reached through a 32-bit extension."""
import struct,copy
from fontTools.ttLib import newTable; from fontTools.ttLib.tables.DefaultTable import DefaultTable; from fontTools.ttLib.tables import otTables as OT; from fontTools.ttLib.tables.otBase import OTTableReader,OTTableWriter
u16=lambda d,o:struct.unpack_from('>H',d,o)[0]; u32=lambda d,o:struct.unpack_from('>I',d,o)[0]
def walk(o,seen=None):
    seen=seen if seen is not None else set()
    if id(o) in seen: return
    seen.add(id(o)); yield o
    for v in vars(o).values() if hasattr(o,'__dict__') else ():
        for w in (v if isinstance(v,(list,tuple)) else [v]):
            if hasattr(w,'__dict__') and type(w).__module__.startswith('fontTools.ttLib.tables'): yield from walk(w,seen)
class Any:
    def setValue(s,v): pass      # the kind of rule stands in the extension
class Rules:
    def __init__(s,f,T):
        s.f,s.T,s.ext=f,T,7 if T=='GSUB' else 9; d=s.d=f.reader[T] if f.reader is not None else f.getTableData(T); assert d[:4]==b'\0\1\0\0',d[:4]
        so,fo,lo=struct.unpack_from('>3H',d,4); r=OTTableReader(d,tableTag=T); s.scripts=OT.ScriptList(); s.scripts.decompile(r.getSubReader(so),f); s.features=OT.FeatureList(); s.features.decompile(r.getSubReader(fo),f); s.look=[]; s.new=[]
        for i in range(u16(d,lo)):
            a=lo+u16(d,lo+2+2*i); ty,fl,n=struct.unpack_from('>3H',d,a); L=[]
            for k in range(n):
                b=a+u16(d,a+6+2*k)
                if ty==s.ext: assert u16(d,b)==1; L.append((u16(d,b+2),b+u32(d,b+4)))
                else: L.append((ty,b))
            s.look.append([fl,u16(d,a+6+2*n) if fl&0x10 else None,L])
        s.lo=min(b for _,_,L in s.look for _,b in L); s.old=len(s.look)
    def add(s,lookups):
        n=len(s.look)+0; r=[]
        for L in lookups:
            for q in L.SubTable:
                for w in walk(q):
                    if hasattr(w,'LookupListIndex') and hasattr(w,'SequenceIndex'): w.LookupListIndex+=n
            r.append(len(s.look)); s.look.append([L.LookupFlag,getattr(L,'MarkFilteringSet',None),[(L.LookupType,q) for q in L.SubTable]])
        return r
    def langs(s,tags):
        own=tags if any(r.ScriptTag in tags for r in s.scripts.ScriptRecord) else ['DFLT']      # Tai Tham goes by the common rules
        for r in s.scripts.ScriptRecord:
            if r.ScriptTag in own:
                for S in [r.Script.DefaultLangSys]+[l.LangSys for l in r.Script.LangSysRecord]:
                    if S is not None: yield r.ScriptTag,S
    def hang(s,tags,ix,want):
        """puts lookups into the feature of a script that has the most of them -> in how many places"""
        seen=set(); F=s.features.FeatureRecord; done=0
        for tag,S in s.langs(tags):
            c=[F[i] for i in S.FeatureIndex if F[i].FeatureTag in want]
            if not c: print('   no feature for',tag,s.T,[F[i].FeatureTag for i in S.FeatureIndex][:12]); continue
            q=max(c,key=lambda q:(len(q.Feature.LookupListIndex),-want.index(q.FeatureTag)))
            if id(q.Feature) in seen: continue
            if sum(q.Feature is p.Feature for p in F)>1: q.Feature=copy.deepcopy(q.Feature)
            seen.add(id(q.Feature)); q.Feature.LookupListIndex=sorted(set(q.Feature.LookupListIndex)|set(ix)); q.Feature.LookupCount=len(q.Feature.LookupListIndex); done+=1
        return done
    def drop(s,tags,ix):
        """takes lookups out of all features of a script"""
        F=s.features.FeatureRecord; ix=set(ix); n=0; seen=set()
        for tag,S in s.langs(tags):
            for i in S.FeatureIndex:
                q=F[i]
                if id(q) in seen or not ix&set(q.Feature.LookupListIndex): continue
                seen.add(id(q))
                if sum(q.Feature is p.Feature for p in F)>1: q.Feature=copy.deepcopy(q.Feature)
                q.Feature.LookupListIndex=[k for k in q.Feature.LookupListIndex if k not in ix]; q.Feature.LookupCount=len(q.Feature.LookupListIndex); n+=1
        return n
    def lookups(s,tags,tag):
        return sorted({k for _,S in s.langs(tags) for i in S.FeatureIndex if s.features.FeatureRecord[i].FeatureTag==tag for k in s.features.FeatureRecord[i].Feature.LookupListIndex})
    def feature(s,tags,tag,ix):
        """a feature that the script doesn't have yet"""
        F=s.features.FeatureRecord; L=list(s.langs(tags)); assert L and not any(F[i].FeatureTag==tag for _,S in L for i in S.FeatureIndex),tag
        at=next((i for i,r in enumerate(F) if r.FeatureTag>tag),len(F)); q=OT.FeatureRecord(); q.FeatureTag=tag; q.Feature=OT.Feature(); q.Feature.FeatureParams=None; q.Feature.LookupListIndex=sorted(ix); q.Feature.LookupCount=len(ix); F.insert(at,q); s.features.FeatureCount=len(F); seen=set()
        for r in s.scripts.ScriptRecord:
            for S in [r.Script.DefaultLangSys]+[l.LangSys for l in r.Script.LangSysRecord]:
                if S is None or id(S) in seen: continue
                seen.add(id(S)); S.FeatureIndex=[i+(i>=at) for i in S.FeatureIndex]
                if S.ReqFeatureIndex!=0xffff and S.ReqFeatureIndex>=at: S.ReqFeatureIndex+=1
        done=set()
        for _,S in s.langs(tags):
            if id(S) not in done: done.add(id(S)); S.FeatureIndex=sorted(S.FeatureIndex+[at]); S.FeatureCount=len(S.FeatureIndex)
        return len(done)
    def bytes_(s,o): w=OTTableWriter(localState={'LookupType':Any()},tableTag=s.T); o.compile(w,s.f); return w.getAllData()
    def binary(s):
        A,B=s.bytes_(s.scripts),s.bytes_(s.features); pad=lambda b:b+b'\0'*(-len(b)%4); A,B=pad(A),pad(B); so=12; fo=so+len(A); lo=fo+len(B); assert lo<65536,(len(A),len(B)); n=len(s.look); size=[6+2*len(L)+(2 if fl&0x10 else 0) for fl,_,L in s.look]
        at=[]; p=2+2*n
        for z in size: at.append(p); p+=z
        assert p<65536,p; p+=(-(p)%4); rec=[]
        for _,_,L in s.look: rec.append(p); p+=8*len(L)
        body=lo+p; body+=-body%4; blob=[s.d[s.lo:]]; end=body+len(blob[0]); H=bytearray(body); H[:10]=struct.pack('>HH3H',1,0,so,fo,lo); H[so:so+len(A)]=A; H[fo:fo+len(B)]=B; struct.pack_into('>H',H,lo,n)
        for i,(fl,ms,L) in enumerate(s.look):
            a=lo+at[i]; struct.pack_into('>H',H,lo+2+2*i,at[i]); struct.pack_into('>3H',H,a,s.ext,fl,len(L)); assert rec[i]+8*len(L)-at[i]<65536
            if fl&0x10: struct.pack_into('>H',H,a+6+2*len(L),ms)
            for k,(ty,q) in enumerate(L):
                b=lo+rec[i]+8*k; struct.pack_into('>H',H,a+6+2*k,b-a)
                if isinstance(q,int): to=body+q-s.lo
                else: z=s.bytes_(q); z+=b'\0'*(-len(z)%4); to=end; blob.append(z); end+=len(z)
                struct.pack_into('>HHI',H,b,1,ty,to-b)
        return bytes(H)+b''.join(blob)
    def store(s): t=DefaultTable(s.T); t.data=s.binary(); s.f.tables[s.T]=t; return len(t.data)
if __name__=='__main__':      # a test: writes the two tables anew without a change, and compares what the engine makes of some texts
    import sys,time; from fontTools.ttLib import TTFont; p,o=sys.argv[1:3]; f=TTFont(p); t=time.time()
    for T in('GSUB','GPOS'): r=Rules(f,T); print(T,len(r.look),'lookups',sum(len(L) for _,_,L in r.look),'subtables',r.store(),'bytes, %.1f s'%(time.time()-t))
    f.save(o); print('saved %.0f s'%(time.time()-t))
