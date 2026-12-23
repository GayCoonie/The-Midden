"""run the solver for many scripts, four at a time, the same log for each"""
import sys,json,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('/home/claude/own/probe.json')); L=[(r[0],r[2]) for r in sorted(P,key=lambda r:-r[5]) if r[5]>0 and r[2] not in('Zyyy','Zinh','Arab','Mong')] if len(sys.argv)<2 else [tuple(a.split(':')) for a in sys.argv[1:]]
os.makedirs('/tmp/log',exist_ok=True)
def go(a):
    t=time.time(); subprocess.run(['timeout','900','python3','auto.py',':'.join(a)],stdout=open(f'/tmp/log/{a[0]}_{a[1]}.txt','w'),stderr=subprocess.STDOUT); return a,round(time.time()-t)
with ThreadPoolExecutor(4) as e:
    for a,t in e.map(go,L): print(*a,t,flush=True)
