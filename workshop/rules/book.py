"""book.py - reads and writes the rule files, in a form that people can read: JSON with one line for each rule. An array is a tuple; {"$l": []} a list, {"$s": []} a set, {"$d": [[key, value]]} a dictionary whose keys are not text,
{"$g": n} the set of glyphs number n in "sets", {"$r": [first, rest, conditions]} a rule, {"$p": [before, inside, after, changes]} a rule for a stretch, {"$b": [pairs, rows]} pairs that are left alone behind one of these rows."""
import json,pickle,glob,os,sys
def dump(d,p):
    pool={}; 
    def e(x):
        if isinstance(x,Rule): return {'$r':[{'$d':sorted([k,list(v)] for k,v in x.first.items())},list(x.rest),{'$d':[[k,{'$g':pool.setdefault(tuple(sorted(v)),len(pool))}] for k,v in sorted(x.co.items())]}]}
        if isinstance(x,Span): return {'$p':[[{'$g':pool.setdefault(tuple(sorted(q)),len(pool))} for q in z] for z in (x.before,x.inside,x.after)]+[{'$d':[[i,{'$d':sorted([a,b] for a,b in m.items())}] for i,m in sorted(x.do.items())]}]}
        if isinstance(x,Rules): return {'$T' if isinstance(x,Table) else '$S' if isinstance(x,Spans) else '$R':[e(y) for y in x]}
        if isinstance(x,Barred): return {'$b':[e(dict(x)),e(x.after)]}
        if isinstance(x,(set,frozenset)): return {'$s' if isinstance(x,set) else '$f':sorted(map(e,x),key=str)}
        if isinstance(x,tuple): return [e(y) for y in x]
        if isinstance(x,list): return {'$l':[e(y) for y in x]}
        if isinstance(x,dict): return {k:e(v) for k,v in x.items()} if all(isinstance(k,str) and k[:1]!='$' for k in x) else {'$d':[[e(k),e(v)] for k,v in x.items()]}
        if hasattr(x,'item'): return x.item()
        return x
    from learn import Rule,Rules,Table,Span,Spans,Barred
    q=e(d); js=lambda x: json.dumps(x,ensure_ascii=False,separators=(',',':')); s=js({'sets':[list(k) for k in pool],'data':q}).replace('{"$r":','\n{"$r":').replace('],["','],["').replace(',"layers":',',\n"layers":'); open(p,'w',encoding='utf8').write(s+'\n')
def load(p):
    from learn import Rule,Rules,Table,Span,Spans,Barred
    J=json.load(open(p,encoding='utf8')); pool=[frozenset(x) for x in J['sets']]
    def e(x):
        if isinstance(x,list): return tuple(map(e,x))
        if isinstance(x,dict):
            if len(x)==1:
                k,v=next(iter(x.items()))
                if k=='$r': return Rule({a:tuple(b) for a,b in v[0]['$d']},tuple(v[1]),{a:pool[b['$g']] for a,b in v[2]['$d']})
                if k=='$p': return Span(*[[pool[q['$g']] for q in z] for z in v[:3]],e(v[3]))
                if k=='$S': return Spans(map(e,v))
                if k=='$b': return Barred(e(v[0]),e(v[1]))
                if k=='$R': return Rules(map(e,v))
                if k=='$T': return Table(map(e,v))
                if k=='$s': return set(map(e,v))
                if k=='$f': return frozenset(map(e,v))
                if k=='$l': return list(map(e,v))
                if k=='$d': return {e(a):e(b) for a,b in v}
            return {k:e(v) for k,v in x.items()}
        return x
    return e(J['data'])
