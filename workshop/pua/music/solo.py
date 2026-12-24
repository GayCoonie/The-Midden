"""solo.py FAM COLS WxH N OUTPREFIX - the finished ink alone, in N sheets"""
import mstore; from mstore import *; import drawgl
sys.path[:0]=['/home/claude/w/code']
fam,cols,cell,n,out=sys.argv[1:6]; G=pickle.load(open(f'/tmp/mus/ink_{fam}.pkl','rb')); C=sorted(G); k=-(-len(C)//int(n))
for i in range(int(n)): drawgl.sheet(G,C[i*k:i*k+k],f'{out}{i+1}.png',cell=tuple(map(int,cell.split('x'))),cols=int(cols))
