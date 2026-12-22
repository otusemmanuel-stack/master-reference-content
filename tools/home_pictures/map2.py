exec(open('map.py').read().split("import glob\n")[0])
GAP=7
strong={k for k in FIX if out[k]==FIX[k]}
def cands(k):
    t=L[str(k)]['theme'].lower().replace('’',"'"); c=[]
    for rx,ps in R:
        if re.search(rx,t): c+=[p.replace('oil','lamp') for p in ps.split() if p.replace('oil','lamp') not in c]
    return c
near=lambda k,p:[j for j in range(max(1,k-GAP+1),min(N,k+GAP-1)+1) if j!=k and out[j]==p]
pool=['sunrise','candle','flowers','rainbow','door','hills','olive','lake','book','seedling','boat','stream','vine','sheep','compass','grove','glory','wheat','dove','home']
gen=[]
for rnd in range(6):
    for k in range(1,N+1):
        hit=near(k,out[k])
        if not hit or (k in strong and any(j not in strong for j in hit)) : continue
        opt=[p for p in cands(k) if not near(k,p)]
        if opt: out[k]=min(opt,key=lambda p:list(out.values()).count(p)); continue
        opt=[p for p in pool if not near(k,p)]
        if opt: out[k]=min(opt,key=lambda p:list(out.values()).count(p)); gen.append(k)
v=[(k,out[k]) for k in out if near(k,out[k])]; print('left',v); print('general pick:',[(k,L[str(k)]['theme'],out[k]) for k in sorted(set(gen))])
print(collections.Counter(out.values()).most_common(8))
json.dump({'out':out,'S':S},open('map2.json','w'))
for k,ps in {76:'glass rock pray rainbow',83:'boat rainbow door hills sunrise',134:'dove flowers bridge candle sunrise',185:'cosmos lamp flowers sunrise',230:'home rainbow flowers sunrise',284:'compass candle book scroll',338:'door temple sunrise candle'}.items():
    q=[p for p in ps.split() if not near(k,p)]
    if q: out[k]=q[0]
    print(k,out[k])
assert not [k for k in out if near(k,out[k])]
json.dump({'v':1,'days':[out[k] for k in range(1,N+1)],'season':S},open('/home/claude/master-reference-content/daily/art/map.json','w'),separators=(',',':'))
