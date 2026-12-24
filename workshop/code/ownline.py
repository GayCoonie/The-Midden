"""ownline.py - signs whose drawing writes one stroke as its two edges. The brush goes thin where two lines run side by side, to keep the white between them open, so these strokes came out as two hairs.
They get one line through the middle here. U+FFED, a solid square that was drawn as nested frames, is painted whole.
Nine notes with a stem, U+1D15E to U+1D164, U+1D1BE and U+1D1C0, are put together from the paths of their head, stem and flags. Read off a picture as one shape, most had a stem as thin as a hair, and the half note ran into a hook.
Run it after pixelfill.py and before reink.py. It replaces the paths of these signs and nothing else, so it can be run again."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
from outl import read_skb
from store import O,unpack,cmap
from skb import *
HOOK=[(402,672),(400,602),(401,530),(401,457),(403,384),(407,311),(413,238),(421,165),(434,100),(455,48),(484,6),(520,-22),(562,-38),(610,-47),(655,-45),(696,-34),(730,-17),(756,8),(771,38),(778,76),(778,120),(774,201)]
TICK=[(330,796),(348,779),(368,755),(384,729),(396,702),(404,672)]
MIDDLE={'sini':{      # the strokes that are single in the stored drawing stay: they are named by where they begin
  0x191CD:([(TICK,0,0),(HOOK,0,2)],()),
  0x191CE:([(TICK,0,0),(HOOK,0,2)],((563,480),)),
  0x191CF:([(TICK,0,0),(HOOK,0,2)],((495,446),))},
 'kana':{
  0x3121:([([(216,566),(318,576),(396,592),(465,604),(535,617),(624,632),(690,646),(724,650)],0,0),([(726,640),(691,535),(645,446),(593,364),(536,288),(473,219),(403,156),(328,99),(247,49),(160,5)],0,2),([(316,399),(380,374),(441,345),(499,318),(551,289),(598,258),(641,226),(676,190),(705,154),(726,115),(733,72)],2,0)],()),
  0x31BF:([([(304,634),(333,616),(359,591),(371,558),(368,510),(356,450),(337,385),(313,320),(285,256),(253,196),(218,141),(180,92),(142,50),(117,27)],0,2),([(560,628),(598,575),(634,518),(669,459),(701,396),(730,334),(755,274),(775,216),(790,163),(799,114),(802,72)],2,0)],())}}
for st,L in MIDDLE.items():
    sk=read_skb(O+f'sk_{st}.skb')
    for c,(new,keep) in L.items():
        a,ss=unpack(sk[c]); old=[s for s in ss if any(abs(s.p[0][0]-x)+abs(s.p[0][1]-y)<4 for x,y in keep)]; assert len(old)==len(keep),hex(c)
        sk[c]=pack(c,[S([(x,y,1.0) for x,y in p],STROKE,b,e) for p,b,e in new]+old,a)
    if st=='kana': sk[0xFFED]=pack(0xFFED,[S([(108,221,1.0),(402,221,1.0),(402,475,1.0),(108,475,1.0)],FILL,fl=NEWGRP)],1000)
    write_skb(O+f'sk_{st}.skb',list(sk.values())); print(st,'one line through the middle:',' '.join('%X'%c for c in L),'and FFED whole' if st=='kana' else '')
sk=read_skb(O+'sk_NotoMusic.skb'); key=cmap('NotoMusic'); path=lambda c: unpack(sk[key[c]])[1]; aside=lambda c,d: [s.map(lambda x,y:(x+d,y)) for s in path(c)]; stem=path(0x1d165)[0].p[0][0]
NOTES={0x1d15e:(0x1d157,),0x1d15f:(0x1d158,),**{0x1d160+i:(0x1d158,0x1d16e+i) for i in range(5)},0x1d1be:(0x1d1ba,0x1d16e),0x1d1c0:(0x1d1ba,0x1d16f)}
for c,(h,*flag) in NOTES.items():      # the stem goes up at the right edge of a round head, and in the middle of an old square one
    head=path(h); X=[p[0] for s in head for p in s.p]; x={0x1d157:max(X)-6,0x1d158:max(X)-24,0x1d1ba:(min(X)+max(X))/2}[h]; a,_=unpack(sk[key[c]]); sk[key[c]]=pack(key[c],[*head,*aside(0x1d165,x-stem),*(z for f in flag for z in aside(f,x-14))],a)
write_skb(O+'sk_NotoMusic.skb',list(sk.values())); print('NotoMusic notes put together from their parts:',len(NOTES))
