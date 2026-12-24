"""build_artifact.py - the playground for claude.ai: the same page, with the line that its search reads. It goes up with page/fonts/*.woff2 beside it."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import os
s=open('/home/claude/w/page/index.html',encoding='utf8').read(); a='<title>The Midden: Wodewose, Ringmend and Wuduwasa</title>'; assert s.count(a)==1
m='A playground for three typefaces that each hold all 172,636 graphic characters of Unicode 18 and 15,186 that Unicode left out. Type on a bench with stylistic sets, color palettes and a slider, paint with a raccoon tail, throw loose letters around, read old texts in dead and invented scripts and search the whole character set by name or number. Loud, crowded and colorful, like a rubbish heap in the moonlight.'
s=s.replace(a,a+'\n<meta name="claude:search" content="%s">'%m).replace('<!doctype html>','<!DOCTYPE html>',1); os.makedirs('/home/claude/w/up/artifact',exist_ok=True); open('/home/claude/w/up/artifact/index.html','w',encoding='utf8').write(s); print(len(s.encode()),s[:60].replace('\n',' '))
