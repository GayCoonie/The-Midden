"""ownline.py - signs whose stored path is a double line. Two lines that run side by side make the pen go thin, to keep the white between them open, so the stroke came out as two hairs.
These get one line through the middle. thin.py finds such signs: it measures how thick every character is beside its neighbours"""
import sys; sys.path.insert(0,'/home/claude/w/code'); from skb import pack,S
TICK=([(318,800),(345,772),(370,738),(392,700),(410,655)],0,0)
HOOK=[(405,690),(403,645),(403,600),(402,500),(403,400),(408,300),(418,200),(433,115),(452,50),(482,5),(525,-30),(580,-47),(640,-46),(695,-32),(740,-5),(768,35),(778,90),(778,145),(774,201)]
LIST={0x3121:[([(216,566),(300,577),(400,598),(500,615),(600,632),(690,648),(724,650)],0,0),([(726,640),(690,535),(645,446),(593,364),(536,288),(473,219),(403,156),(328,99),(247,49),(160,5)],0,2),
              ([(316,399),(380,374),(441,344),(498,311),(550,277),(598,243),(640,207),(676,167),(706,122),(730,76)],2,0)],
      0x191cd:[TICK,(HOOK,0,2)],
      0x191ce:[TICK,(HOOK,0,2),([(563,480),(508,415),(449,353),(389,293),(326,234),(294,205)],0,2)],
      0x191cf:[TICK,(HOOK,0,2),([(495,446),(535,422),(568,396),(595,367),(622,318)],2,0)]}
def lines(store,where):
    return {where[c][1]:pack(where[c][1],[S([(x,y,1.) for x,y in p],0,a,b,0,999.) for p,a,b in L],1000.) for c,L in LIST.items() if where[c][0]==store}
