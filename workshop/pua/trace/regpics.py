"""regpics.py - pictures of the registry's further scripts -> regpics.npz (bits) and regnames.json. Run with python3 -I.
The pictures are rendered from Fairfax HD (Kreative Software, SIL OFL 1.1), the font of the registry itself. Nothing else is taken from the font: no outline, no width, no code; the names come from the table pua.html that lies beside it."""
import json,sys,numpy as np; sys.path.insert(0,'/tmp/reg'); from rend import pic,N
TAKE='Kinya,Ilianore,Syai,Verdurian,Aui,Xaini,Mizarian,Zirinka,Sarkai,Thelwik,Olaetyan,Telarasso,Ophidian,Seussian Latin Extensions,Sylabitsa,Amlin,Visible Speech,Monofon,Dni,Aurebesh,Tonal,Glaitha-A,Glaitha-B,Orokin,Martin Hexadecimal Numerals,Whitaker Hexadecimal Numerals,Cylenian,Syrrin,Graflect,Deini,Niji,Iranic,Tassarunese,Zese,Grawlixes,Aiha,Derani,Braille Supplement,Yapiri,Quikscript,Hacm,Liparxe,Shaleian,Zbalermorna,Titi Pula,Shidinn,Klingon,Tengwar,Tahano Veno,Aliphbepf,Voynich,Pikto,Sadalian'.split(',')
from fontTools.ttLib import TTFont
have=set(TTFont('/home/claude/goth/family/Wodewose-Regular.ttf',lazy=True).getBestCmap()) if len(sys.argv)<2 else set(json.load(open(sys.argv[1])))
Z={}; M={}
for cp,b,n,*_ in N:
    s=b.rsplit(' - ',1)[0]; c=int(cp,16)
    if s in TAKE and c not in have: a=pic(c)[40:800]>127; Z['%X'%c]=np.packbits(a); M['%X'%c]=(s,n)
np.savez_compressed('/home/claude/w/pua/trace/regpics.npz',**Z); json.dump(M,open('/home/claude/w/pua/trace/regnames.json','w'),ensure_ascii=False,indent=0); print(len(Z))
