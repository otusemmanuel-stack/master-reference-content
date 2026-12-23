import sys
exec(open('big.py').read()); exec(open('lib2.py').read())
FRN.update({'Ezra':'Esdras','2 John':'2 Jean','Song of Solomon':'Cantique des Cantiques','Numbers':'Nombres','Leviticus':'Lévitique','Exodus':'Exode','Joshua':'Josué','Enos':'Énos','Jeremiah':'Jérémie','Philemon':'Philémon','Philippians':'Philippiens','3 John':'3 Jean','Omni':'Omni','4 Nephi':'4 Néphi','Words of Mormon':'Paroles de Mormon','1 Chronicles':'1 Chroniques'})
def ty(t): 
    t=t.replace('\\u00a0','\u00a0'); t=re.sub(r'«\s*','«\u00a0',t); t=re.sub(r'\s*»','\u00a0»',t); return t
def loadd(fn):
    P=[]
    for ln in open(fn,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln: continue
        f=ln.split('|')
        if ln[0]=='#':
            assert len(f)==4,ln[:60]; P.append(dict(id=f[0][1:],q=[find(x) for x in f[1].split(';')],m=ty(f[2]),mf=ty(f[3]),c=[]))
        else:
            assert len(f)==7,(len(f),ln[:80]); c=dict(say=(ty(f[0]),ty(f[1])),truth=(ty(f[2]),ty(f[3])),ref=f[4],v={})
            for z,k in enumerate(('en','fr')):
                try: c['v'][k]=cut(k,f[4],f[5+z])
                except Exception as e: print('CUT',P[-1]['id'],k,f[4],f[5+z],repr(e)[:50]); c['v'][k]=cut(k,f[4],'..')
            P[-1]['c'].append(c)
    return P
def report(P):
    used={}
    ids={p['id'] for p in P}
    for v in {x['id'] for x in IX['teaching'].values()}|set():
        if v in ids: continue
        for c in json.load(open(G+f'historical/{v}.json'))['en']['cards']: used.setdefault(c['ref'],[]).append(v)
    for p in P:
        if len(p['c'])!=3: print('COUNT',p['id'],len(p['c']))
        for q in p['q']:
            b=check(p,re.sub(r'\[\[SOURCE.*?\]\]','',ANS[q],flags=re.S))
            if b: print('ANSWER',p['id'],b)
        for c in p['c']:
            r=c['v']['en'][0]
            if r in used: print('USED',p['id'],r,used[r])
            used.setdefault(r,[]).append(p['id'])
            for k in('en','fr'):
                w=len(c['v'][k][1].split())
                if w>48: print('LONG',p['id'],k,r,w)
            for t in c['say']+c['truth']+(p['m'],p['mf']):
                if '—' in t or '–' in t: print('DASH',p['id'],t[:50])
                if re.search(r'\bJesus\b(?! Christ)',t) or re.search(r'\bJésus\b(?!-Christ)',t): print('NAME',p['id'],t[:70])
            for t in (c['say'][1],c['truth'][1],p['mf']):
                if re.search(r'[^\u00a0 ][?!;:]',t): print('FRPUNCT',p['id'],re.findall(r'.{12}[^\u00a0 ][?!;:]',t))
                if re.search(r' [?!;:]',t): print('FRSP',p['id'])
def pages(P):
    ref=json.load(open(G+'historical/t-grace.json')); o={}
    for p in P:
        d={'v':1}
        for z,k in enumerate(('en','fr')):
            d[k]=dict(title=ref[k]['title'],intro=ref[k]['intro'],cards=[dict(say=c['say'][z],truth=c['truth'][z],ref=c['v'][k][0],verse=c['v'][k][1]) for c in p['c']],closing=dict(label=ref[k]['closing']['label'],text=(p['m'],p['mf'])[z]))
        o[p['id']]=d
    return o
if __name__=='__main__':
    P=[]
    for f in sys.argv[1:]: P+=loadd(f)
    print('pages',len(P)); report(P)
    for p in P:
        for c in p['c']: print(p['id'],'|',*c['v']['en'],'||',*c['v']['fr'])
