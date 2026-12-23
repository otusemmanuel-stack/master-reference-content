import sys; FF=sys.argv[1]; sys.argv=["x"]
exec(open('deep.py').read().split("if __name__")[0])
at={'t-commands':2,'t-knowledge':0,'t-titles':0,'t-repent':0,'t-intelligence':1,'t-spirits':0,'t-offering':1}
D=G+'historical/'; ix=json.load(open(D+'index.json'))
for p in loadd(FF):
    j=json.load(open(D+p['id']+'.json')); c=p['c'][0]
    for z,k in enumerate(('en','fr')):
        j[k]['cards'][at[p['id']]]=dict(say=c['say'][z],truth=c['truth'][z],ref=c['v'][k][0],verse=c['v'][k][1])
    json.dump(j,open(D+p['id']+'.json','w'),ensure_ascii=False,indent=1)
    for x in ix['teaching'].values():
        if x['id']==p['id']: x['v']+=1
for x in ix['teaching'].values():
    if x['id']=='d-forgive-after': x['v']=2
json.dump(ix,open(D+'index.json','w'),ensure_ascii=False,indent=1)
