"""plain.py : makes out/sub2, the source fonts as placecheck.py and rulefix.py compare with them. All are links to out/sub, except the merged Noto font. That one keeps two sets of Devanagari letters and changes between them too late, and bb.py has the repair. Without it the right form of ट्र counts as a wrong one"""
import os,sys; sys.path[:0]=['/home/claude/w/rules','/home/claude/w/code']
import bb
A='/home/claude/w/out/sub/'; B='/home/claude/w/out/sub2/'; os.makedirs(B,exist_ok=True)
for f in os.listdir(A):
    if f!='liv.ttf' and not os.path.lexists(B+f): os.symlink(A+f,B+f)
s,t=bb.source('liv'); t.save(B+'liv.ttf'); print(B+'liv.ttf',os.path.getsize(B+'liv.ttf'))
