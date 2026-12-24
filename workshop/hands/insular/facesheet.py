"""facesheet.py OUT.png 'LINES|LINES' [size] - inks glyphs of the face straight from the lines and lays them out"""
import sys,cov
from derive import *
def show(out,rows,size=70,w=1900,lead=1.55,F=cov.FW):
    pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); G=[c for c in dict.fromkeys(''.join(rows)) if F.glyph(ord(c))]
    o=run('W',[pack(ord(c),F.glyph(ord(c)).s,F.glyph(ord(c)).adv,F.glyph(ord(c)).hs,fine=1) for c in G],pr['LATW'].strip('"')+' AXIS=0','/tmp/fs'); miss=[c for r in rows for c in r if c not in G and c!=' ']; print('missing',''.join(miss))
    sheet([[o.get(ord(c)) for c in l] for l in rows],out,size=size,w=w,lead=lead)
if __name__=='__main__': show(sys.argv[1],sys.argv[2].split('|'),int(sys.argv[3]) if len(sys.argv)>3 else 70)
