"""stats.py LIM [SOURCE:SCRIPT] - how many tables the rules of each script take, and how big they are"""
import book,sys,glob,pickle,os,time; from auto import *
def one(p,lim,big=False):
    d=book.load(p); b=os.path.basename(p)[:-5]
    if not d.get('layers') : return b,0,0,0,0,0
    learn.TIGHT=True; learn.LIM=lim; S,t=source(d['name']); L=Layout(bare(t)); t0=time.time(); nr=0
    for r in d['layers']:
        if isinstance(r,tuple): learn.put(L,r[0],d['late'],d['tag'],keep=r[1],flag=r[2] if len(r)>2 else 0); nr+=len(r[0])
        else: learn.put(L,r,d['late'],d['tag']); nr+=len(r)
    from fontTools.ttLib.tables.otBase import OTTableWriter,CountReference
    z=[]
    for l in L.L['GSUB']:
        for e in l.SubTable:
            w=OTTableWriter(tableTag='GSUB'); w['LookupType']=CountReference({'LookupType':None},'LookupType'); e.ExtSubTable.compile(w,t)
            try: z.append(len(w.getAllData()))
            except Exception as x: z.append(10**6)
    return b,nr,len(L.L['GSUB']),len(z),sum(z),max(z)
if __name__=='__main__':
    P=[f'/home/claude/w/rules/sol/{a.replace(":","_")}.json' for a in sys.argv[2:]] or sorted(glob.glob('/home/claude/w/rules/sol/*.json')); from multiprocessing import Pool as MP
    with MP(3) as m: r=[m.apply_async(one,(p,int(sys.argv[1]))) for p in P if 'znam' not in p and 'Sgnw' not in p]; r=[x.get() for x in r]
    for x in sorted(r,key=lambda x:-x[3])[:40]: print(*x)
    for k in('liv','his'): print(k,[sum(x[i] for x in r if x[0].startswith(k)) for i in(1,2,3,4)])
