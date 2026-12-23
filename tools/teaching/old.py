import json,collections,sys
G='/home/claude/master-reference-content/historical/'
d=json.load(open(G+'index.json')); m=collections.OrderedDict()
for q,x in d['teaching'].items():
    if x['id'][0]=='t': m.setdefault(x['id'],[]).append(q)
if len(sys.argv)<2:
    for k,v in m.items(): print(k,'|',v[0][:75],len(v))
else:
    for k in sys.argv[1:]:
        p=json.load(open(G+k+'.json')); print('#',k,m[k])
        for a,b in zip(p['en']['cards'],p['fr']['cards']): print(' S',a['say'],'/',b['say'],'\n T',a['truth'],'/',b['truth'],'\n V',a['ref'],a['verse'],'/',b['verse'])
        print(' =',p['en']['closing']['text'],'/',p['fr']['closing']['text'])
