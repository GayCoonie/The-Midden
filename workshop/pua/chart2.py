"""chart2.py OUT.pdf - every private-use character that the two test fonts hold, block by block: Wodewose left, Ringmend right"""
import sys,csv,html,subprocess; from fontTools.ttLib import TTFont
sys.path[:0]=['/home/claude/w/pua']; import letters as L
O='/home/claude/w/pua/out/'; F={s:TTFont(O+f+'Private-Regular.ttf') for s,f in(('W','Wodewose'),('R','Ringmend'))}; CM={s:f.getBestCmap() for s,f in F.items()}; V=F['W']['name'].getDebugName(5)
R=list(csv.DictReader(open('/tmp/pua/cat/list3.csv'))); seen=set(); B={}
MK=set(L.MARK)|{c for c in CM['W'] if c>=0xE000 and F['W']['hmtx'][CM['W'][c]][0]==0}
for r in R:
    c=int(r['codepoint'],16)
    if c in seen or c not in CM['W'] or c not in CM['R']: continue
    seen.add(c); B.setdefault(r['block'],[]).append((c,r['name'] if 'moved out' not in r['name'] else 'moved to '+r['note'].split()[1]))
ordr=[]; k=lambda b:B[b][0][0]
face=''.join(f"@font-face{{font-family:{s};src:url(file://{O}{f}Private-Regular.ttf)}}" for s,f in(('W','Wodewose'),('R','Ringmend')))
css="@page{size:A4;margin:11mm 9mm}*{box-sizing:border-box}body{margin:0;font:11px/1.35 'DejaVu Sans',sans-serif;color:#1a1714;background:#fff}h1{font-size:20px;margin:0 0 4px}h2{font-size:12px;margin:10px 0 2px;break-after:avoid}.g{display:flex;flex-wrap:wrap}.c{width:10%;height:62px;border:.5px solid #ddd;padding:2px;break-inside:avoid;text-align:center;overflow:hidden;margin:0 -.5px -.5px 0}.c b{display:block;font:600 7px 'DejaVu Sans Mono',monospace;color:#8a3b12;text-align:left;line-height:1.1}.c p{margin:0;height:34px;line-height:34px;display:flex;justify-content:space-evenly;align-items:center;white-space:nowrap}.c i{font-style:normal;font-size:20px}.c s{display:block;text-decoration:none;font-size:4.6px;line-height:1.1;color:#555}"
n=sum(map(len,B.values())); H=f"<h1>Private-use characters for Wodewose and Ringmend</h1><p>{V}, 24 December 2026. {n:,} characters in {len(B)} blocks, at Catrinity's codepoints. In each box: Wodewose left, Ringmend right. Test fonts, not released.</p>"
for b in sorted(B,key=k):
    H+=f'<h2>{html.escape(b)}, {len(B[b])}</h2><div class=g>'
    for c,nm in B[b]:
        d='&#x25cc;' if c in MK else ''; w=max(F[s]['hmtx'][CM[s][c]][0] for s in 'WR'); z=20 if w<1300 else max(5,int(20*1300/w))
        H+=f'<div class=c><b>{c:04X}</b><p><i style="font-family:W;font-size:{z}px">{d}&#x{c:x};</i><i style="font-family:R;font-size:{z}px">{d}&#x{c:x};</i></p><s>{html.escape(nm)}</s></div>'
    H+='</div>'
open('/tmp/pua/chart2.html','w').write('<meta charset=utf-8><title>Private-use characters</title><style>'+face+css+'</style>'+H)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--allow-file-access-from-files','--no-pdf-header-footer','--print-to-pdf='+sys.argv[1],'/tmp/pua/chart2.html'],stderr=subprocess.DEVNULL,timeout=110); print(n,len(B))
