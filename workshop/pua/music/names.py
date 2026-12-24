import csv
N={int(r['codepoint'],16):r['name or standard emoji'] for r in csv.DictReader(open('/mnt/project-files/private-use-characters/characters-by-set.csv',encoding='utf8')) if r['set']=='SMuFL'}
CODE={n:c for c,n in N.items()}
