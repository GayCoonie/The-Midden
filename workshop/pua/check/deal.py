# deal.py : in par_x, FHDIR set. deal.py x KEY... -> /home/claude/blindx/<reader>/NN.png, key
import sys,os,json,random; x=sys.argv[1]; L=sys.argv[3:]; n=int(sys.argv[2]); sys.argv=['x']; P=f'/home/claude/par_{x}'; os.environ['FHDIR']=P+'/f/'; sys.path[:0]=[P+'/blind/r4',P+'/blind']
import pair4 as P4; from multiprocessing import Pool
def one(k):
    try: im,ky,W=P4.compare(k,0,seed=151); return k,im,{'changed':ky,'words':W}
    except Exception as e: return k,None,repr(e)[:200]
if __name__=='__main__':
    out=f'/home/claude/blind{x}/'; os.makedirs(out+'answers',exist_ok=True)
    with Pool(3) as p: R=p.map(one,L,chunksize=1)
    bad=[(k,i) for k,im,i in R if im is None]; print(x,'failed',bad); R=[r for r in R if r[1] is not None]; random.Random(x).shuffle(R); key={}
    for q,(k,im,i) in enumerate(R):
        a=chr(65+q%n); m=q//n+1; os.makedirs(out+a,exist_ok=True); im.save(out+f'{a}/{m:02d}.png'); key[f'{a}/{m:02d}']=['pair',k,i]
    json.dump(key,open(f'/tmp/pua/key{x}.json','w'),ensure_ascii=False); print(len(R),'pictures',{k:v[1] for k,v in key.items()})
