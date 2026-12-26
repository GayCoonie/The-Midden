import sys,json,os; os.chdir('/home/claude/w/rules'); sys.path.insert(0,'.'); sys.argv=['x']
import grid; from multiprocessing import Pool
WJ=json.load(open('words.json'))
def go(sc):
    try: return sc,grid.grid(sc,sorted(WJ.get(sc,[])))
    except Exception as e: return sc,str(e)
if __name__=='__main__':
    S='Deva Gujr Mlym Beng Telu Khmr Mymr Knda Gran Zanb Java Newa Bali Sidd Tirh Gonm Kawi Orya Kthi Nand Bhks Guru Modi Taml Diak Sinh Shrd Takr Dogr Khoj Sind Soyo Gong Mand Saur'.split()
    with Pool(4) as P: R=dict(P.imap_unordered(go,S))
    print({k:(len(v) if isinstance(v,list) else v) for k,v in R.items()}); json.dump({k:v for k,v in R.items() if isinstance(v,list)},open('/home/claude/w/out/grid.json','w'),ensure_ascii=False)
