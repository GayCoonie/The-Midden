"""chart.py FONT OUT.pdf NAME CHARS.csv - every private-use character of a font, block by block, as a PDF that can be zoomed. CHARS.csv is catrinity-characters.csv (codepoint, name, block)"""
import sys,csv; sys.path.insert(0,'/home/claude/w/pua'); import shape,cairocffi as cairo
from fontTools.ttLib import TTFont
path,out,title,chars=sys.argv[1:5]; cm=sorted(c for c in TTFont(path,lazy=True).getBestCmap() if 0xE000<=c<=0xF8FF or c>=0xF0000)
B={int(r['codepoint'],16):r['block'] for r in csv.DictReader(open(chars,encoding='utf8'))}; own=lambda c: B.get(c) or ('The fonts\' own ornaments' if 0x10FF80<=c<=0x10FF8F else 'Sitelen Pona' if 0xF1900<=c<=0xF19FF else 'Titi Pula' if 0xF1C40<=c<=0xF1C7F else 'More')
import json
REG={int(k,16):v for k,v in json.load(open('/home/claude/w/pua/trace/regnames.json')).items()}; FULL={'Aui':'aUI','Dni':"D'ni",'Zirinka':'Ziri:nka','Sylabitsa':'Sylabitsa and Sylabica'}
for c,(b,n) in REG.items(): B.setdefault(c,FULL.get(b,b))
MUF={c for c in cm if 0xE000<=c<=0xF8FF and c not in B}
for c in MUF: B[c]='Medieval letters (MUFI) on free places'
G=[]
cm.sort(key=lambda c:(c in MUF,c))
for c in cm:
    b=own(c)
    if G and G[-1][0]==b: G[-1][1].append(c)
    else: G.append((b,[c]))
W,H=595,842; M=34; N=16; cw=(W-2*M)/N; ch=42; f=shape.setup(path); sf=cairo.PDFSurface(out,W,H); cr=cairo.Context(sf); page=1; k=1/f.face.upem
def BOX(c):
    g=f.get_nominal_glyph(c); e=f.get_glyph_extents(g) if g else None
    return (e.x_bearing,e.y_bearing+e.height,e.x_bearing+e.width,e.y_bearing) if e and e.width else None
def text(s,x,y,z,g=0,right=False):
    cr.select_font_face('DejaVu Sans'); cr.set_font_size(z); cr.set_source_rgb(g,g,g); w=cr.text_extents(s)[4]; cr.move_to(x-w if right else x,y); cr.show_text(s)
def new():
    global page,y
    text(str(page),W-M,H-18,7,.45,True); text(f'{title}, private-use characters',M,H-18,7,.45); sf.show_page(); page+=1; y=M
cr.set_source_rgb(0,0,0); shape.draw(cr,f,shape.line(f,title),M,M+30,38*k); text(f'{len(cm):,} private-use characters at the codepoints that other fonts use. 24 December 2026, a draft.',M,M+54,8,.35); y=M+74
for b,L in G:
    if y+22+ch>H-34: new()
    text(b,M,y+10,9.5,.1); text(f'{len(L)}',W-M,y+10,7,.45,True); y+=17
    for i in range(0,len(L),N):
        if y+ch>H-34: new(); text(b+', continued',M,y+9,7.5,.4); y+=14
        for j,c in enumerate(L[i:i+N]):
            x=M+j*cw; cr.set_source_rgb(.8,.8,.8); cr.set_line_width(.3); cr.rectangle(x,y,cw,ch); cr.stroke(); text('%X'%c,x+2,y+6.5,4.6,.45)
            s=21*k; ex=BOX(c); wd=(ex[2]-ex[0])*s if ex else 0; q=min(1,(cw-3)/wd) if wd else 1; cr.set_source_rgb(0,0,0)
            if ex:
                t=shape.line(f,chr(c)); up=min(0,y+ch-2-(y+30-ex[1]*s*q)); p=t.glyph_positions[0]; p0=(p.x_offset if len(t.glyph_positions)==1 else 0); shape.draw(cr,f,t,x+cw/2-((ex[0]+ex[2])/2+p0)*s*q,y+30+up,s*q)
        y+=ch
    y+=8
text(str(page),W-M,H-18,7,.45,True); text(f'{title}, private-use characters',M,H-18,7,.45); sf.finish(); print(out,page,'pages',len(cm))
