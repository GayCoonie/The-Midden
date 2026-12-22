"""graft.py - adds lookups to an already packed GSUB or GPOS without disturbing it: new list and records in front, old bytes behind, new subtables at the end behind 32-bit offsets."""
import struct,copy
from fontTools.ttLib import newTable
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables.DefaultTable import DefaultTable
def cov(g): return struct.pack('>HH',1,len(g))+struct.pack('>%dH'%len(g),*g)
def multiple(gids,mk):
    n=len(gids); h=6+2*n; seq=b''.join(struct.pack('>HHH',2,g,mk) for g in gids); return struct.pack('>HHH',1,h+6*n,n)+struct.pack('>%dH'%n,*[h+6*i for i in range(n)])+seq+cov(gids)
def markbase(gids,spots,mk):
    """one mark (class 0, anchor at its origin) on many bases"""
    mc=cov([mk]); ma=struct.pack('>HHH',1,0,6)+struct.pack('>Hhh',1,0,0); bc=cov(gids); u=sorted(set(spots)); off={v:2+2*len(gids)+6*i for i,v in enumerate(u)}; ba=struct.pack('>H',len(gids))+struct.pack('>%dH'%len(gids),*[off[s] for s in spots])+b''.join(struct.pack('>Hhh',1,*v) for v in u)
    assert len(ba)<65536; o1=12; o2=o1+len(mc); o3=o2+len(ma); o4=o3+len(ba); return struct.pack('>HHHHHH',1,o1,o4,1,o2,o3)+mc+ma+ba+bc
def graft(font,tag,new):
    """new = [(feature tag, FeatureParams or None, lookup type, [subtable bytes], join)] ; join=True adds to the script's own feature of that tag"""
    from assemble import addfeature,joinfeature,sortfeatures
    tb=font[tag].table; old=font[tag].compile(font); N=len(tb.LookupList.Lookup); flat=[]
    for e in new:      # an entry may be a function that wants the number of its first lookup
        if callable(e): flat+=e(N+len(flat))
        else: flat.append(e)
    new=[tuple(e)+(0,) if len(e)==5 else tuple(e) for e in flat]; flags=[e[5] for e in new]; new=[e[:5] for e in new]
    for ft,par,ty,subs,join in new:
        d=ot.Lookup(); d.LookupFlag=0; d.SubTable=[]; d.SubTableCount=0; d.LookupType=ty
        if ft is None: tb.LookupList.Lookup.append(d); continue      # only reached from other lookups
        (joinfeature(font,ft,d,tag,par) if join else addfeature(font,ft,d,tag,par))
    sortfeatures(tb); t=newTable(tag); t.table=getattr(ot,tag)(); t.table.Version=0x00010000; t.table.ScriptList=tb.ScriptList; t.table.FeatureList=tb.FeatureList; t.table.LookupList=ot.LookupList(); t.table.LookupList.Lookup=[]; small=t.compile(font); small+=b'\0'*(-len(small)%4)
    P=len(small); n=N+len(new); head=2+2*n; lk=[];x=head; ext={'GSUB':7,'GPOS':9}[tag]
    for ft,par,ty,subs,join in new: lk.append(x); x+=6+2*len(subs)+8*len(subs)
    x+=-x%4; bo=P+x; Lo=struct.unpack_from('>H',old,8)[0]; assert struct.unpack_from('>H',old,Lo)[0]==N; oo=struct.unpack_from('>%dH'%N,old,Lo+2); offs=[bo+Lo+o-P for o in oo]+lk; assert max(offs)<65536,(max(offs),'lookup out of reach')
    out=bytearray(struct.pack('>H',n)+struct.pack('>%dH'%n,*offs)); tail=bytearray(); end=bo+len(old); end+=-end%4; pad=end-bo-len(old)
    for (ft,par,ty,subs,join),lo,fg in zip(new,lk,flags):
        m=len(subs); rec=struct.pack('>HHH',ext,fg,m)+struct.pack('>%dH'%m,*[6+2*m+8*i for i in range(m)])
        for i,s in enumerate(subs): here=P+lo+6+2*m+8*i; rec+=struct.pack('>HHI',1,ty,end+len(tail)-here); tail+=s+b'\0'*(-len(s)%4)
        assert len(out)==lo; out+=rec
    out+=b'\0'*(x-len(out)); s=bytearray(small); struct.pack_into('>H',s,8,P); d=DefaultTable(tag); d.data=bytes(s)+bytes(out)+old+b'\0'*pad+bytes(tail); font.tables[tag]=d; return len(d.data)
