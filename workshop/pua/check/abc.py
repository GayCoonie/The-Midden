# abc.py OUT x HEX,... : print, 1.500, candidate
import sys,os,glob; from PIL import Image,ImageDraw,ImageFont; from fontTools.ttLib import TTFont
out,x=sys.argv[1:3]; L=[int(q,16) for q in sys.argv[3].split(',')]; z=int(sys.argv[4]) if len(sys.argv)>4 else 110
H,N={'g':('goth','Wodewose'),'i':('ins','Wuduwasa'),'r':('ringw','Ringmend')}[x]
def fam(d): return [(p,set(TTFont(p,lazy=True).getBestCmap())) for o in('','Old','HanA','Signs') for p in [f'/home/claude/{H}/{d}/{N}{o}-Regular.ttf']]
ref=[(p,set(TTFont(p,lazy=True).getBestCmap())) for p in ['/home/claude/w/out/sub/lgcx.ttf','/home/claude/w/out/sub/liv.ttf','/home/claude/w/out/sub/his.ttf']+glob.glob('/home/claude/w/out/sub/Noto*.ttf')]
R=[ref,fam('family150'),fam('family')]; W=14; rows=(len(L)+W-1)//W
im=Image.new('L',(z*W,(z*3+16)*rows),255); d=ImageDraw.Draw(im)
for i,c in enumerate(L):
    for j,F in enumerate(R):
        X,Y=i%W*z,(i//W)*(z*3+16)+j*z
        for p,cm in F:
            if c in cm:
                f=ImageFont.truetype(p,int(z*.55),layout_engine=0); b=f.getbbox(chr(c),anchor='ls'); d.text((X+z/2-(b[0]+b[2])/2,Y+z*.7),chr(c),font=f,fill=0,anchor='ls'); break
    d.text((X+4,(i//W)*(z*3+16)+z*3),'%X'%c,fill=100)
im.save(out)
