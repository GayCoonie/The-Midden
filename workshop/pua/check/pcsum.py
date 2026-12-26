import re,sys
for x in sys.argv[1:]:
    def rd(p):
        D={}
        for l in open(p):
            m=re.match(r'(\S+) (\S+) (\S+) (\d+) syllables \| other glyphs (\d+), other place (\d+), dotted ring (\d+) \| in real texts (\d+): (\d+), (\d+), (\d+)',l)
            if m: D[m[1]]=[int(v) for v in m.groups()[3:]]
            elif 'fail' in l: print('FAIL',l[:300])
        return D
    a,b=(rd(f'/home/claude/par_{x}/tmp/pc_{k}.log') for k in('before','after'))
    s=lambda D:[sum(v[i] for v in D.values()) for i in range(8)]
    print(x,'before',s(a)); print(x,'after ',s(b))
    print(' worst after:',[(k,b[k][1:4],a.get(k,[0]*8)[1:4]) for k in sorted(b,key=lambda k:-sum(b[k][1:4]))[:14]])
    print(' real texts still wrong:',[(k,b[k][4:],a.get(k,[0]*8)[4:]) for k in b if sum(b[k][5:])])
    print(' worse than before:',[(k,b[k][1:],a.get(k,[0]*8)[1:]) for k in b if sum(b[k][1:4])>sum(a.get(k,[0]*8)[1:4])])
