import json,re,sys
G='/home/claude/master-reference-content/historical/'
d=json.load(open(G+'index.json')); m={}
for q,x in d['teaching'].items():
    if x['id'][0]=='t': m.setdefault(x['id'],[]).append(q)
done=set()
import glob
for f in glob.glob('e*.txt'): done|=set(re.findall(r'^#(\S+)',open(f).read(),re.M))
R=[k for k in m if k not in done]
a,b=int(sys.argv[1]),int(sys.argv[2]); print(len(R))
for k in R[a:b]:
    p=json.load(open(G+k+'.json')); print('#',k,'|',m[k][0][:80])
    for x,y in zip(p['en']['cards'],p['fr']['cards']):
        print(' ',x['say'],'//',x['truth'],'|',x['ref'],x['verse'][:230],'|',y['verse'][:90])
