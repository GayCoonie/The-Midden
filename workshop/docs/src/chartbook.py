"""chartbook.py FAMILY - binds the chart pages into one PDF: one-bit pictures, tinted paper, a cover, and a bookmark for every block."""
import sys,os,io,json,subprocess; sys.path.insert(0,'/home/claude/w/docs/src'); sys.path.insert(0,'/home/claude/w/code')
from PIL import Image
import pikepdf
from pikepdf import Name,Array,Dictionary,Pdf,Stream,OutlineItem
from base import *; from manuals import fx
fam=sys.argv[1]; k={'Wodewose':'W','Wuduwasa':'I','Ringmend':'R'}[fam]; D=f'/home/claude/w/docs/charts/{fam}/'; IX=json.load(open(D+'index.json')); N=max(int(x[1:4]) for x in os.listdir(D) if x.endswith('.png'))
TINT={'W':[('f6e6c4','22140c'),('e9f5cf','12382b'),('ffe3d0','5b0f1f'),('dfe6ff','262a86'),('f7d98a','2b1a10'),('f3d3e6','4a1230')],'I':[('f0dfb4','3a2313'),('dfeee4','0f4a3c'),('fbe3d0','6d1c0a'),('dfe6f7','16305e'),('f6dc93','4a2e00'),('ead3e6','4a1747')],'R':[('ece6ff','1d1129'),('ffd1ea','3a0ca3'),('e9ffb0','06281a'),('ffe9a8','5b2a86'),('c8fff0','0b2a2a'),('ffd9c2','6a040f')]}[k]
W,H=2190,3008; pw,ph=W*72/210,H*72/210
cover=pg({'W':'ox','I':'moss','R':'night'}[k],('<div class="ic" style="font-size:54mm;line-height:1.1;font-palette:--i3;margin:16mm 0 0 -2mm;white-space:nowrap">Wuduwasa</div><div class="ic" style="font-size:24mm;line-height:1.12;font-palette:--i3;margin-top:6mm">every glyph</div>') if k=='I' else ('<div class="wc" style="font-size:%smm;line-height:1;font-palette:--w3;margin:16mm 0 0 -3mm;white-space:nowrap">Wodewose</div><div class="wc" style="font-size:24mm;line-height:1.08;font-palette:--w3;margin-top:6mm">every glyph</div>'%64) if k=='W' else ('<div class="rc" style="font-size:%smm;line-height:1;font-palette:--r1;margin:20mm 0 0 -3mm;white-space:nowrap;%s">Ringmend</div><div class="rc" style="font-size:24mm;line-height:1.08;font-palette:--r2;margin-top:6mm">every glyph</div>'%(60,fx('ss03'))),wall={'W':'狸ᚹཀ𓃠Жꝏकشሀ','I':'狸ꝺཀ𓃠Жꝏकشሀ','R':'狸ᚱཀ𓃠Жꝏकشሀ'}[k],wallfont=k.lower(),wsize='44mm')
note='<p style="position:relative;font-size:17pt;line-height:1.45;max-width:190mm;margin-top:9mm">All 172,636 graphic characters of Unicode 18, 32 to a row, in the order of their numbers. After them come the characters from outside Unicode, set by set, and what the files Scholar, Music and Code hold beyond that. The number at the left of a row belongs to its first cell. Every block has a bookmark.</p>'
cover=cover.replace('</section>',note+'</section>')
size=('%.2fmm'%(W/210*25.4),'%.2fmm'%(H/210*25.4)); src='/tmp/cover%s.html'%k; open(src,'w',encoding='utf8').write(doc(fam+', every glyph',[cover.replace('data-bare','')],'@page{size:%s %s}.pg{width:%s;height:%s;padding:18mm}.pg>.no{display:none}'%(*size,*size),k)); open('/tmp/print%s.py'%k,'w').write(PRINT); print(subprocess.run([sys.executable,'/tmp/print%s.py'%k,src,'/tmp/cover%s.pdf'%k,*size],capture_output=True,text=True).stdout.strip())
pdf=Pdf.open('/tmp/cover%s.pdf'%k); assert len(pdf.pages)==1,len(pdf.pages)
first={}
for b,p in IX: first.setdefault(p,b)
for p in range(1,N+1):
    im=Image.open(D+'p%03d.png'%p).convert('1'); buf=io.BytesIO(); im.save(buf,'TIFF',compression='group4',strip_size=1<<30); t=Image.open(buf); off,ln=t.tag_v2[273],t.tag_v2[279]; assert len(off)==1; raw=buf.getvalue()[off[0]:off[0]+ln[0]]; wz=t.tag_v2[262]      # 0 = white is zero
    bg,fg=TINT[(p-1)//2%len(TINT)]; x=Stream(pdf,raw); x.Type=Name.XObject; x.Subtype=Name.Image; x.Width,x.Height=im.size; x.BitsPerComponent=1; x.Filter=Name.CCITTFaxDecode; x.DecodeParms=Dictionary(K=-1,Columns=im.size[0],Rows=im.size[1],BlackIs1=False)
    x.ColorSpace=Array([Name.Indexed,Name.DeviceRGB,1,pikepdf.String(bytes.fromhex(fg+bg))])
    page=pdf.add_blank_page(page_size=(pw,ph)); page.Resources=Dictionary(XObject=Dictionary(I=pdf.make_indirect(x))); page.Contents=Stream(pdf,b'q %.3f 0 0 %.3f 0 0 cm /I Do Q'%(pw,ph))
with pdf.open_outline() as o:
    for b,p in IX: o.root.append(OutlineItem(b,p))
pdf.docinfo['/Title']=fam+', every glyph'; pdf.docinfo['/Author']='Coonie, with Claude'; out=OUT+f'{fam} every glyph.pdf'; pdf.save(out,compress_streams=True,object_stream_mode=pikepdf.ObjectStreamMode.generate); print(out,len(pdf.pages),os.path.getsize(out))
