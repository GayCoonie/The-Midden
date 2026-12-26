"""collect.py - puts the variable and color files and Music beside the others and gives every file of a family the same version number"""
import sys,re,os,shutil,json; from fontTools.ttLib import TTFont
from concurrent.futures import ProcessPoolExecutor as P
FAM={'Wodewose':('goth','1.510'),'Ringmend':('ringw','1.510'),'Wuduwasa':('ins','1.010')}
def ver(p,q,v):
    f=TTFont(p,recalcBBoxes=False,recalcTimestamp=False,lazy=True); f['head'].fontRevision=float(v)
    if 'CFF ' in f:
        t=f['CFF '].cff.topDictIndex[0]; hasattr(t,'version') and setattr(t,'version',v)
    for z in f['name'].names:
        if z.nameID in(3,5): z.string=re.sub(r'\d\.\d{3}( beta)?',v,z.toUnicode(),count=1)
    f.save(q+'.tmp'); os.replace(q+'.tmp',q); return q
if __name__=='__main__':
    J=[]
    for n,(w,v) in FAM.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        d=f'/home/claude/{w}/family/'
        for k in('Variable','Color','ColorFlat'): J.append((f'/home/claude/{w}/fonts/{n}-{k}.ttf',f'{d}{n}-{k}.ttf',v))
        J.append((f'/tmp/mus/out/{n} Music.otf',f'{d}{n}Music-Regular.otf',v)); shutil.copy(f'/tmp/mus/out/{n} Music.json',d+f'{n}Music.json')
        for k in('Regular','Old-Regular','HanA-Regular','HanB-Regular','HanC-Regular','Signs-Regular','Duployan-Regular','Scholar-Regular','Code-Regular','CodeMono-Regular'):
            p=d+(f'{n}-Regular.ttf' if k=='Regular' else f'{n}{k}.ttf'); s=TTFont(p,lazy=True)['name'].getDebugName(5)
            if not re.fullmatch(r'Version '+re.escape(v)+'.*',s) or 'beta' in s: J.append((p,p,v)); print('was',p.split('/')[-1],s)
    with P(4) as e: [print('ok',x.split('/')[-1]) for x in e.map(ver,*zip(*J))]
