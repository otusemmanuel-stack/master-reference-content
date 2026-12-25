"""Puts the lists of the recordings in place: voices/<mark>.json for every answer, and lessons/heart.json and
lessons/michael.json for the audio lessons, which use the same recordings. The sound itself is in the release "voices".
Run: python publish.py <folder with the .json files of record.py>"""
import json,os,sys,glob,re
HERE=os.path.dirname(os.path.abspath(__file__));REPO=os.path.join(HERE,'..','..')
sys.path.insert(0,HERE)
from record import mark,answers,VOICES,REF
sys.path.insert(0,os.path.join(HERE,'..','lessons'))
from topics import TOPICS
POINTS=json.load(open(os.path.join(HERE,'..','lessons','points.json')))
OUT=os.path.join(REPO,'voices');os.makedirs(OUT,exist_ok=True);unclear=[]
for f in glob.glob(sys.argv[1]+'/**/*.json',recursive=True):
    d=json.load(open(f));p=f"{OUT}/{d['mark']}.json";a=json.load(open(p)) if os.path.exists(p) else {}
    if a.get('say')!=d['say']: a={'q':d['q'],'say':d['say']}
    a[d['voice']]={'f':d['file'],'b':d['bytes'],'ms':d['ms'],'t':d['at']}
    json.dump(a,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    unclear+=[[d['voice'],d['q']]+x for x in d['low']]
live={i['match']:i for i in json.load(open(REPO+'/qa/corrections.json'))['items']}
now={mark(i['match'],i['answer']) for i in answers()}
for v in VOICES:
    topics=[]
    for sec,pic,qs in TOPICS:
        parts=[]
        for q in qs:
            p=f"{OUT}/{mark(q,live[q]['answer'])}.json";d=json.load(open(p)) if os.path.exists(p) else {}
            if v not in d: break
            r=[]
            for t,s in zip(d[v]['t'],d['say']):
                for m in re.findall(REF,s):
                    if m not in [x[0] for x in r]: r.append([m,t])
            parts.append(dict(q=q,file=d[v]['f'],bytes=d[v]['b'],ms=d[v]['ms'],point=POINTS.get(q,''),refs=r,cues=[[t,s] for t,s in zip(d[v]['t'],d['say'])]))
        if len(parts)==len(qs): topics.append(dict(section=sec,picture=pic,parts=parts))
    if len(topics)==len(TOPICS): json.dump(dict(v=1,topics=topics),open(f'{REPO}/lessons/{v}.json','w'),ensure_ascii=False,separators=(',',':'))
    else: print(v,'lessons are not complete yet:',len(topics),'of',len(TOPICS))
have=sum(os.path.exists(f'{OUT}/{m}.json') for m in now);print(have,'of',len(now),'answers are recorded')
if unclear: json.dump(unclear,open(OUT+'/unclear.txt','w'),ensure_ascii=False,indent=0)
