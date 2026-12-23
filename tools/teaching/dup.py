import json,collections
G='/home/claude/master-reference-content/historical/'
d=json.load(open(G+'index.json')); m=collections.defaultdict(list)
for q,x in d['teaching'].items(): m[x['id']].append((q,x['v']))
P={k:json.load(open(G+k+'.json')) for k in m}
ks=sorted(m)
W=lambda t:set(w for w in __import__('re').findall(r"[a-z’]+",t.lower()) if len(w)>3)
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        for c in P[a]['en']['cards']:
            for e in P[b]['en']['cards']:
                if c['ref']==e['ref'] or c['say']==e['say'] or c['truth']==e['truth']:
                    print(a,b,'|',c['ref'],'|',c['say'],'//',c['truth'],'|||',e['ref'],'|',e['say'],'//',e['truth'])
for k in ks:
    if k.endswith('-2') or k+'-2' in ks: print(k,m[k])
