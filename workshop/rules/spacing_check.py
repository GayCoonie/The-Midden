import pickle,sys; sys.path.insert(0,'/home/claude/w/code')
import numpy as np; from ucd import *
for st in 'WR':
    M=pickle.load(open(f'/home/claude/w/out/lgc_{st}.pkl','rb')); D=pickle.load(open(f'/home/claude/w/out/{st}_lgc.pkl','rb')); A=[];H=[]; mono=set()
    for c,n in M['UNI'].items():
        o=D[n]; 
        if not len(o[3]) or CAT[c][0]!='L': continue
        r=(o[0],o[3].min(),o[0]-o[3].max()); (A if M['G'][n][2]=='skel' else H).append(r)
        if 'MATHEMATICAL MONOSPACE' in NAME[c]: mono.add(o[0])
    print(st,'traced',np.median(A,0),'hand',np.median(H,0),'mono widths',mono)
