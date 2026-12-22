"""gwpins.py - collects from GlyphWiki's full history every pinned version of a part ("u66b4-07@2") that any current glyph needs, straight or through other parts,
and the last version of names that no longer exist. Writes data/gw_pins.json.xz, which kage.py reads. Needs src/gw/dump_all_versions.txt (958 MB, from glyphwiki.org/dump.tar.gz);
nothing else does, so the Workshop archive carries only the result."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,lzma,time,re
P='/home/claude/w/src/gw/'; t0=time.time(); new={}
def rows(path):
    with open(path,encoding='utf8') as f:
        for l in f:
            i=l.find('|'); j=l.find('|',i+1)
            if j>0: yield l[:i].strip().replace('\\@','@'),l[j+1:].strip()
def refs(d):
    for ln in d.split('$'):
        c=ln.split(':')
        if len(c)>=8 and c[0].split('.')[0]=='99': yield c[7]
new=dict(rows(P+'dump_newest_only.txt')); F={}; V={}; none=set(); todo={r for d in new.values() for r in refs(d) if '@' in r or r not in new}
print('current glyphs',len(new),'| first wants',len(todo),round(time.time()-t0),flush=True)
while todo:
    bare={n for n in todo if '@' not in n}; got={}
    for n,d in rows(P+'dump_all_versions.txt'):
        if n in todo: got[n]=d
        elif '@' in n:
            b,v=n.rsplit('@',1)
            if b in bare and v.isdigit() and int(v)>V.get(b,0): V[b]=int(v); got[b]=d
    F.update(got); none|=todo-set(got)
    nxt={r for d in got.values() for r in refs(d) if ('@' in r or r not in new) and r not in F and r not in none}
    # a version that was never saved falls back to the name without its number
    nxt|={n.split('@')[0] for n in todo-set(got) if '@' in n and n.split('@')[0] not in new and n.split('@')[0] not in F and n.split('@')[0] not in none}
    print('fetched',len(got),'next',len(nxt),round(time.time()-t0),flush=True); todo=nxt
s=json.dumps(F,ensure_ascii=False,separators=(',',':'),sort_keys=True).encode()
with lzma.open('/home/claude/w/data/gw_pins.json.xz','wb',preset=6) as f: f.write(s)
print('kept',len(F),'versions,',len(s),'bytes before packing | not in the history',len(none),sorted(none)[:20])
