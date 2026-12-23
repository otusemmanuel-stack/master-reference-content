import sys,glob
F=sorted(glob.glob('before[0-9]*.txt')); sys.argv=['x']
exec(open('lib2.py').read())
out=[]
for f in F:
    L=[l.rstrip('\n').replace('\\u00a0','\u00a0') for l in open(f) if l.strip()]; assert len(L)%6==0,len(L)
    for i in range(0,len(L),6):
        q=find(L[i]); a=L[i+1].split('|'); C=[x.split('|') for x in L[i+2:i+6]]
        assert len(a)==2 and all(len(x)==3 for x in C),(L[i],[len(x) for x in C])
        out.append(dict(match=q,ask=a[0],ask_fr=a[1],choices=C[0],choices_fr=C[1],says=C[2],says_fr=C[3]))
        for t in a+sum(C,[]):
            assert '—' not in t and not re.search(r'\bJesus\b(?! Christ)|\bJésus\b(?!-Christ)',t),t
        for t in [a[1]]+C[1]+C[3]:
            if re.search(r'[^\u00a0][?!;:]',t) : print('FR',t)
        if max(map(len,C[0]+C[1]))>50: print('LONG',[x for x in C[0]+C[1] if len(x)>50])
assert len({x['match'] for x in out})==len(out)
json.dump(dict(v=1,items=out),open('/home/claude/master-reference-content/qa/before.json','w'),ensure_ascii=False,indent=1); print(len(out))
for x in out: print(' ',x['match'])
