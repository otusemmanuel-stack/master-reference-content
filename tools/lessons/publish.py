"""Puts the finished recordings and their list in lessons/. Old recordings that no lesson uses are removed."""
import json,os,shutil,glob
import re
from topics import TOPICS
# points.json: the main point of each answer, word for word from the answer. The page at the end of a part shows it.
POINTS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'points.json')))
REF=re.search(r"^REF=r'(.*)'$",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'record.py')).read(),re.M)[1]
def refs(cues):
    out=[]
    for ms,t in cues:
        for m in re.findall(REF,t):
            if m not in [x[0] for x in out]: out.append([m,ms])
    return out
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','lessons');W=os.environ.get('LESSON_WORK','/home/claude/tts')+'/out/'
os.makedirs(OUT,exist_ok=True);made={}
for f in glob.glob(W+'*.json'):
    d=json.load(open(f));made[d['q']]=d
topics=[];used={'index.json'}
for sec,pic,qs in TOPICS:
    if not all(q in made for q in qs): print('not recorded yet:',sec);continue
    parts=[]
    for q in qs:
        d=made[q];shutil.copy(W+d['file'],OUT);used.add(d['file'])
        parts.append(dict(q=q,file=d['file'],bytes=os.path.getsize(W+d['file']),ms=d['ms'],point=POINTS.get(q,''),refs=refs(d['cues']),cues=d['cues']))
    topics.append(dict(section=sec,picture=pic,parts=parts))
json.dump(dict(v=1,topics=topics),open(OUT+'/index.json','w'),ensure_ascii=False,separators=(',',':'))
for f in os.listdir(OUT):
    if f not in used: os.remove(os.path.join(OUT,f))
for t in topics:
    for p in t['parts']:
        if not p['point']: print('no main point yet:',p['q'])
print(len(topics),'topics',sum(p['ms'] for t in topics for p in t['parts'])//60000,'minutes')
