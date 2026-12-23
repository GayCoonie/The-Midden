"""words.py - real words for the learner and the tests: names of languages, countries, days, months, currencies and units in CLDR, through babel. -> words.json, by script"""
import sys,re,json; from fontTools import unicodedata as UD
from collections import Counter,defaultdict
def words():
    from babel import Locale,localedata
    W=set()
    def eat(o):
        if isinstance(o,str): W.update(x for x in re.split(r'[\s\x00-\x7f]+',o) if x)
        elif hasattr(o,'items'):
            for v in o.values(): eat(v)
    for l in localedata.locale_identifiers():
        try: L=Locale.parse(l,sep='_')
        except Exception: continue
        for k in ('languages','territories','scripts','months','days','eras','quarters','day_periods','currencies','variants','measurement_systems'):
            try: eat(getattr(L,k))
            except Exception: pass
        try: eat({k:v for k,v in L._data['unit_patterns'].items()})
        except Exception: pass
    return W
if __name__=='__main__':
    D=defaultdict(list)
    for w in sorted(words()):
        s=Counter(UD.script(c) for c in w if UD.script(c) not in('Zyyy','Zinh')).most_common(1)
        if s: D[s[0][0]].append(w)
    json.dump(D,open('/home/claude/w/rules/words.json' if len(sys.argv)<2 else sys.argv[1],'w',encoding='utf8'),ensure_ascii=False); print({k:len(v) for k,v in D.items()})
