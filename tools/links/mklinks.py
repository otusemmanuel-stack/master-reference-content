import sys; W='--write' in sys.argv; sys.argv=['x']
exec(open('lib2.py').read())
P='/home/claude/master-reference-content/qa/connections.json'
D=json.load(open(P)); C=D['items']; Q=list(ANS); miss=json.load(open('miss.json')); lab={}
import collections,os
c=collections.defaultdict(collections.Counter)
for x in C:
    if x['match'] in miss: continue
    for l in x['links']: c[l['to']][(l['side'],l['side_fr'])]+=1
for k,v in c.items(): lab[k]=v.most_common(1)[0][0]
if os.path.exists('labels.txt'):
    for l in open('labels.txt'):
        if l.strip(): i,a,b=l.rstrip('\n').split('|'); lab[Q[int(i)]]=(a,b)
M={int(a):[int(z) for z in b.split()] for a,b in (l.strip().split(':') for l in open('links.txt') if l.strip())}
print('lines',len(M),'cover',{Q[i] for i in M}==set(miss))
need=sorted({t for v in M.values() for t in v if Q[t] not in lab})
for t in need: print('NEED',t,Q[t])
if not need:
    new=[]
    for i,v in M.items():
        assert i not in v and len(set(v))==3
        L=[lab[Q[t]] for t in v]; assert len({x[0] for x in L})==3 and len({x[1] for x in L})==3,(i,L)
        new.append(dict(match=Q[i],links=[dict(to=Q[t],side=lab[Q[t]][0],side_fr=lab[Q[t]][1]) for t in v]))
        print(i,Q[i][:60],'->',' · '.join(a+' / '+b for a,b in L))
    if W:
        D['items']=[x for x in C if x['match'] not in miss]+new
        json.dump(D,open(P,'w'),ensure_ascii=False,indent=1); print('total',len(D['items']))
