import sys; sys.argv=['x']
exec(open('deep.py').read().split("if __name__")[0])
inv={v:k for k,v in FRN.items()}
ids=sorted({x['id'] for x in IX['teaching'].values()}); 
N=lambda s:re.sub(r'\s+',' ',re.sub(r'[“”«»"]','',s.replace('’',"'").replace('\u00a0',' ').replace('\u202f',' ').replace('…',''))).replace(' ;',';').replace(' :',':').replace(' !','!').replace(' ?','?').strip(' .,;:!?')
bad=0;n=0
for i in ids:
    p=json.load(open(G+f'historical/{i}.json'))
    for a,b in zip(p['en']['cards'],p['fr']['cards']):
        r=a['ref'].replace('Doctrine and Covenants','D&C').replace('Psalm ','Psalms ')
        for k,c in(('en',a),('fr',b)):
            n+=1
            try: full=N(cut(k,r,'..')[1])
            except Exception as e:
                print('REF',i,k,r,repr(e)[:60]); bad+=1; continue
            if N(c['verse']).lower() not in full.lower(): print('DIFF',i,k,r,'\n   ',c['verse'][:160],'\n   ',full[:200]); bad+=1
        try:
            if cut('fr',r,'..')[0]!=b['ref']: print('FRREF',i,cut('fr',r,'..')[0],b['ref'])
        except: pass
print('checked',n,'bad',bad)
