"""sw7.py - SignWriting: runs sw6.py (rules and tests) and keeps the rules for the font builder. -> sol/NotoSansSignWriting_Sgnw.pkl"""
import pickle
src=open('/home/claude/own/sw6.py').read().replace("M.F['GSUB']=L.F['GSUB']","M.F['GSUB']=L.F['GSUB']; M.log=list(L.log[:LN])"); s4=open('/home/claude/own/sw4.py').read()
# the log of sw4 also holds its own first try at mark places: only the substitutions are taken over
exec(src.replace('M.log=list(L.log[:LN])',"M.log=[q for q in L.log if q[0]!='markbase']"))
used={g for g in face}; calls=M.log
pickle.dump(dict(name='NotoSansSignWriting',sc='Sgnw',tag=('sgnw',),late='ccmp',CM={},seeds=[],layers=[],marks=set(face),subs=set(),hist=[dict(C)],cs=[c for c in cm if 0x1d800<=c<=0x1daaf],extra=(),calls=calls,free={g:('uni25CC',) for g in ()}),open('/home/claude/own/sol/NotoSansSignWriting_Sgnw.pkl','wb')); print('kept',len(calls),'calls',[ (c[0],c[3],c[2].get('feats')) for c in calls])
