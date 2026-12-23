import sys; files=sys.argv[1:]; sys.argv=['x']
exec(open('deep.py').read().split("if __name__")[0])
P=[p for f in files for p in loadd(f)]; report(P); o=pages(P)
D=G+'historical/'; ix=json.load(open(D+'index.json')); T=ix['teaching']
for p in P:
    json.dump(o[p['id']],open(D+p['id']+'.json','w'),ensure_ascii=False,indent=1)
    for q in p['q']:
        assert q in T or q in ix['pieces'],q
        assert q not in ix['pieces'],('HISTORY',q)
        T[q]=dict(id=p['id'],v=1,langs=['en','fr'])
json.dump(ix,open(D+'index.json','w'),ensure_ascii=False,indent=1)
ids={}
for q,v in T.items(): ids.setdefault(v['id'],[]).append(q)
print('pages',len(ids),'questions',len(T),'shared',sum(len(v)>1 for v in ids.values()),'extra',sum(len(v)-1 for v in ids.values()))
