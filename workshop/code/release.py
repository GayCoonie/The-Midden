"""release.py OUT - packs the downloads of a release from the repository it is run in: one zip for each family and its first font on its own, the page for offline use, the page in one file, and their checksums.
The same repository always gives the same names and contents. Every zip carries the licences, because the fonts have to travel with them."""
import hashlib,os,shutil,sys,zipfile
LEGAL=['LICENSING.md','THIRD_PARTY_NOTICES.md','AI-AUTHORSHIP.md','LICENSES','docs/licences','docs/licence-by-range.csv','docs/private-use-characters.csv','docs/PROVENANCE.md','docs/KNOWN-BUGS.md']
VERSION={'Wodewose':'1.510','Wuduwasa':'1.010','Ringmend':'1.510'}
FONTS='''{0}, version {1}

Install {0}-Regular.ttf first. It holds Latin, Greek, Cyrillic, the living scripts,
symbols, emoji, invented scripts and other characters that are not in Unicode.

{0}Old        scripts of the past, hieroglyphs among them
{0}HanA       Hangul, kana and the common Han characters
{0}HanB       rare Han, extensions B to F
{0}HanC       the newest Han, seal script, Tangut, Khitan and Jurchen
{0}Signs      SignWriting
{0}Duployan   Duployan shorthand
{0}Scholar    signs that editors of medieval and Greek texts use
{0}Music      2,936 signs for programs that set music. They read the .json file beside it
{0}Code       letters of equal width for code, with the icons of Nerd Fonts
{0}CodeMono   the same, with every icon as narrow as a letter
{0}-Variable  letters with a slider
{0}-Color     six palettes, drawn with gradients
{0}-ColorFlat the same without gradients, for Macs, iPhones and iPads

The manual shows everything the font can do. docs/KNOWN-BUGS.md lists what is still wrong.
You owe nobody a credit for what you make with it. LICENSING.md has the terms for passing on the font files.
{0}Duployan was made with David Corbett's font program. His notice is in OFL.txt.
{0}Code and {0}CodeMono hold brand logos that follow Font Awesome Free (CC BY 4.0).
The line of credit is in OFL.txt, too. Keep it with those two files.

Play with it: https://gaycoonie.github.io/The-Midden/
Everything else: https://github.com/GayCoonie/The-Midden
'''
PAGE='''The Midden, for use without a connection

Open index.html in a browser. The fonts folder has to stay beside it.
docs/KNOWN-BUGS.md lists what is still wrong in the fonts.

Online: https://gaycoonie.github.io/The-Midden/
Everything else: https://github.com/GayCoonie/The-Midden
'''
def walk(p):
    if os.path.isfile(p): return [p]
    return sorted(os.path.join(d,f) for d,_,fs in os.walk(p) for f in fs)
def pack(out,top,files,readme):
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        def add(name,data):
            i=zipfile.ZipInfo(top+'/'+name,(2026,12,26,12,0,0)); i.external_attr=0o644<<16; i.compress_type=zipfile.ZIP_STORED if name.endswith(('.woff2','.pdf','.png')) else zipfile.ZIP_DEFLATED; z.writestr(i,data)
        add('README.txt',readme.replace('\n','\r\n'))
        for src,name in files: add(name,open(src,'rb').read())
        for p in LEGAL:
            for f in walk(p): add(f.replace(os.sep,'/'),open(f,'rb').read())
def family(out,fam):
    shutil.copyfile(f'fonts/{fam}-Regular.ttf',f'{out}/{fam}-Regular.ttf')
    pack(f'{out}/{fam}.zip',fam,[(f'fonts/{f}',f) for f in sorted(os.listdir('fonts')) if f.startswith(fam) or f in('OFL.txt','Apache-2.0.txt')]+[(f'docs/{fam} manual.pdf',f'{fam} manual.pdf')],FONTS.format(fam,VERSION[fam]))
def page(out):
    pack(f'{out}/The-Midden-offline.zip','The-Midden',[(f,f[len('site/'):].replace(os.sep,'/')) for f in walk('site') if not f.endswith('pocket.html')],PAGE)
    shutil.copyfile('site/pocket.html',f'{out}/The-Midden-pocket.html')
def sums(out):
    L=[f for f in sorted(os.listdir(out)) if f!='SHA256SUMS.txt']
    open(f'{out}/SHA256SUMS.txt','w',newline='\n').write(''.join(f"{hashlib.sha256(open(f'{out}/{f}','rb').read()).hexdigest()}  {f}\n" for f in L))
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    o=os.path.abspath(sys.argv[1]); os.makedirs(o,exist_ok=True); assert os.path.isdir('fonts') and os.path.isdir('site'),'run this from the top of the repository'
    with ProcessPoolExecutor(3) as ex:
        for j in [ex.submit(family,o,'Wodewose'),ex.submit(family,o,'Wuduwasa'),ex.submit(family,o,'Ringmend'),ex.submit(page,o)]: j.result()
    sums(o); print(open(f'{o}/SHA256SUMS.txt').read(),end='')
