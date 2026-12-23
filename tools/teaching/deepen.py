import sys; FF=sys.argv[1:]; sys.argv=['x']
exec(open('deep.py').read().split("if __name__")[0])
D=G+'historical/'; ix=json.load(open(D+'index.json')); T=ix['teaching']; n=0; allw=[]; out={}
used={}
for v in {x['id'] for x in T.values()}:
    for c in json.load(open(D+v+'.json'))['en']['cards']: used.setdefault(c['ref'],set()).add(v)
def chk(i,t):
    if '—' in t[0]+t[1]: print('DASH',i,t[0][:40])
    if re.search(r'\bJesus\b(?! Christ)',t[0]) or re.search(r'\bJésus\b(?!-Christ)',t[1]): print('NAME',i,t[0][:60])
    if re.search(r'[^\u00a0 ][?!;:]',t[1]): print('FRP',i,t[1][:60])
for f in FF:
  for b in open(f,encoding='utf8').read().split('#')[1:]:
    L=[l for l in b.split('\n') if l.strip()]; i=L[0].strip(); j=json.load(open(D+i+'.json')); k=0; say=None
    for l in L[1:]:
        if l[0]=='@': say=[ty(x) for x in l[1:].split('|')]; chk(i,say); assert len(say)==2; continue
        if l=='=': k+=1; continue
        if l[0]=='!':
            q=l[1:].split('|'); assert len(q)==7,(i,l[:50]); say=[ty(q[0]),ty(q[1])]; t=[ty(q[2]),ty(q[3])]; vv=[cut('en',q[4],q[5]),cut('fr',q[4],q[6])]
            for z,a in enumerate(('en','fr')): j[a]['cards'][k]['ref'],j[a]['cards'][k]['verse']=vv[z][:2]
            if used.get(vv[0][0],set())-{i}: print('USED',i,vv[0][0],used[vv[0][0]])
            qs=[x for x,y in T.items() if y['id']==i]
            for x in qs:
                r=check(dict(id=i,q=[x],m='',mf='',c=[dict(say=say,truth=t,ref=q[4],v=dict(en=vv[0],fr=vv[1]))]),re.sub(r'\[\[SOURCE.*?\]\]','',ANS[x],flags=re.S))
                if r: print('ANSWER',i,r)
            print(i,vv)
        else:
            t=[ty(x) for x in l.split('|')]; assert len(t)==2,(i,l[:50])
        chk(i,t)
        for z,a in enumerate(('en','fr')):
            j[a]['cards'][k]['truth']=t[z]
            if say: j[a]['cards'][k]['say']=say[z]
        w=len(t[0].split()); allw.append(w)
        if w<25: print('SHORT',i,w)
        say=None; k+=1
    assert k==3,(i,k); out[i]=j; n+=1
print('pages',n,'avg words',sum(allw)/len(allw))
if '--write' in open('mode').read():
    for i,j in out.items():
        json.dump(j,open(D+i+'.json','w'),ensure_ascii=False,indent=1)
        for x in T.values():
            if x['id']==i: x['v']+=1
    json.dump(ix,open(D+'index.json','w'),ensure_ascii=False,indent=1); print('written')
