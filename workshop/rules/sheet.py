"""sheet.py STYLE VOLUME OUT.png [SCRIPTS] - the same words in the font of version 1.100 and in the new one, one row for each script"""
import subprocess; from place import *
FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:'Old',6:'Signs'}
def main(st,v,out,only=(),n=5,size=30,per=26):
    names=pickle.load(open(f'/home/claude/w/out/own_names_{st}{v}.pkl','rb')); fn=f'{FAM[st]}{VN[v]}-Regular.ttf'; rows=[]
    for a,(nm,dx,scs) in names.items():
        for sc in scs:
            if only and sc not in only or sc in('Zyyy','Sgnw'): continue
            s=load(a,sc); R=random.Random(11); W=[w for w in s.words() if 3<len(w)<11]; T=R.sample(W,min(len(W),n)); 
            while len(T)<n:
                t=s.plain(R)
                if 1<len(t)<9: T.append(t)
            rows.append((sc,'  '.join(T)))
    outs=[]
    for i in range(0,len(rows),per):
        h=f"""<meta charset=utf8><style>@font-face{{font-family:a;src:url(/home/claude/w/src/v1100/{fn})}}@font-face{{font-family:b;src:url(/home/claude/w/fonts/{fn})}}
body{{margin:8px;background:#fff;width:1500px}}td{{font-size:{size}px;line-height:1.75;white-space:nowrap;max-width:690px;overflow:hidden;border-bottom:1px solid #ccc;padding:2px 10px}}td:first-child{{font:14px sans-serif;width:44px}}.a{{font-family:a;color:#444}}.b{{font-family:b}}</style><table>"""+''.join(f'<tr><td>{sc}<td class=a dir=auto>{t}<td class=b dir=auto>{t}' for sc,t in rows[i:i+per])+'</table>'
        p=out.replace('.png',f'{i//per}.png'); os.makedirs('/tmp/pic',exist_ok=True); open('/tmp/pic/p.html','w',encoding='utf8').write(h); open('/tmp/pic/p.js','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1530,height:900}}}});await p.goto('file:///tmp/pic/p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({{path:'{p}',fullPage:true}});await b.close()}})()"); subprocess.run(['node','/tmp/pic/p.js'],check=True); outs.append(p)
    print(outs)
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4:])
