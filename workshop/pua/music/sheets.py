"""sheets.py FAM COLS WxH CODE-CODE ... OUT.png - finished ink beside the printed signs"""
import mstore; from mstore import *; from names import *; import drawgl
sys.path[:0]=[os.environ.get('WS','/home/claude/w')+'/code']
fam,cols,cell=sys.argv[1:4]; out=sys.argv[-1]; G=pickle.load(open(f'/tmp/mus/ink_{fam}.pkl','rb')); C=[]
for a in sys.argv[4:-1]: x,y=(a.split('-')+[a])[:2]; C+=[c for c in range(int(x,16),int(y,16)+1) if c in G]
drawgl.sheet(G,C,out,mpic,orig,cell=tuple(map(int,cell.split('x'))),cols=int(cols))
