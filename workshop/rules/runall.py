"""run the solver for many scripts, four at a time, the same log for each"""
import sys,json,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('/home/claude/w/rules/probe.json')); L=[(r[0],r[2]) for r in sorted(P,key=lambda r:-r[5]) if r[5]>0 and r[2] not in('Zyyy','Zinh') and r[0]!='NotoSerifKhojki' and r[2] not in('Tibt','Soyo')]; L=[('liv','Mong'),('liv','Arab'),('liv','Syrc')]+[a for a in L if a[1] not in('Mong','Arab','Syrc')]+[('liv','Rjng'),('liv','Tglg'),('liv','Tagb'),('liv','Hmng'),('liv','Tavt'),('liv','Nagm')] if len(sys.argv)<2 else [tuple(a.split(':')) for a in sys.argv[1:]]
os.makedirs('/tmp/log',exist_ok=True)
def go(a):
    t=time.time(); subprocess.run(['timeout',os.environ.get('LIMIT','900'),'python3','auto.py',':'.join(a)],stdout=open(f'/tmp/log/{a[0]}_{a[1]}.txt','w'),stderr=subprocess.STDOUT); return a,round(time.time()-t)
with ThreadPoolExecutor(4) as e:
    from concurrent.futures import as_completed
    for f in as_completed([e.submit(go,a) for a in L]): print(*f.result()[0],f.result()[1],flush=True)
