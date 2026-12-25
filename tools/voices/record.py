"""Records the app's answers with two natural voices (Kokoro, Apache-2.0): heart (woman) and michael (man).

It runs on GitHub, many parts at the same time: Actions tab, "Record the answers", Run workflow.
By hand: python record.py <shard> <shards> [out folder]   then   python publish.py <out folder>

A recording is named by a mark made from the question and the answer. The app makes the same mark from the
words on the screen, so an answer that was changed is never read with old words: it is simply recorded again.
Every sentence is listened to by a second program (Whisper). If it was not clear, it is read again.
names.txt says how the names in the scriptures are said."""
import json,re,subprocess,sys,os,hashlib,difflib,numpy as np,soundfile as sf
from scipy.signal import resample_poly
HERE=os.path.dirname(os.path.abspath(__file__));REPO=os.path.join(HERE,'..','..');W=os.environ.get('VOICE_WORK','/tmp/voices')
VOICES={'heart':'af_heart','michael':'am_michael'};R=24000
REF=r'(?:Articles of Faith|(?:[1-4] )?(?:Doctrine and Covenants|Joseph Smith-History|Joseph Smith-Matthew|Words of Mormon|Song of Solomon|[A-Z][a-z]+)) \d+:\d+(?:[–-]\d+)?'
O={'1':'First','2':'Second','3':'Third','4':'Fourth'}
def mark(q,a): return hashlib.sha1((q.strip()+'\n'+a.strip()).encode()).hexdigest()[:16]
def ref(m):
    b,c,v,w=re.match(r'(.*) (\d+):(\d+)(?:[–-](\d+))?',m).groups();b=re.sub(r'^([1-4]) ',lambda k:O[k[1]]+' ',b).replace('-',' ')
    if b=='Doctrine and Covenants': b+=' section'
    if b=='Articles of Faith': return f'Articles of Faith, number {v}'
    return f"{b} {c}, verse{'s '+v+' to '+w if w else ' '+v}"
def year(m): return f"{ {'18':'eighteen','19':'nineteen','20':'twenty'}[m[1]]} {'hundred' if m[2]=='00' else m[2] if int(m[2])>9 else 'oh '+m[2][1]}"
PAST=[('his home, read a promise','his home, red a promise'),('Nazareth and read from','Nazareth and red from'),('Abinadi read the','Abinadi red the'),('read with Revelation','red with Revelation'),('Read with Hebrews','Red with Hebrews')]
SAY={'JESUS':'Jesus','ZION':'Zion','I AM THAT I AM':'I am that I am','I AM':'I am','LORD':'Lord','GOD':'God','HOLINESS TO THE':'Holiness to the','JEHOVAH':'Jehovah','AD':'A D','shew':'show','Shew':'Show','shewed':'showed','sheweth':'showeth','Separate me':'Seperate me','Judæa':'Judea','II':'the Second','VIII':'the Eighth'}
def spoken(t):
    for a,b in PAST:t=t.replace(a,b)
    t=re.sub(REF,lambda m:ref(m[0]),t)
    t=re.sub(r'\b(\d+):(\d+)(?:[–-](\d+))?\b',lambda m:f"{m[1]}, verse{'s '+m[2]+' to '+m[3] if m[3] else ' '+m[2]}",t)
    t=re.sub(r'\b(1[89]|20)(\d\d)\b',year,t);t=re.sub(r'(\d)[–](\d)',r'\1 to \2',t);t=re.sub(r'\s*(--|—)\s*',', ',t)
    if re.search(r'\b[A-Z]{4,}\b.*\b[A-Z]{4,}\b',t): t=re.sub(r'\b[A-Z]{2,}\b',lambda m:m[0].capitalize(),t)
    for a,b in SAY.items():t=re.sub(rf'\b{re.escape(a)}\b',b,t)
    return re.sub(r'\s+',' ',re.sub(r'[“”"*\[\]_]','',t)).replace('’',"'").replace('‘',"'").strip()
def join(a):
    o=[]
    for x in a:
        if o and (len(x.split())<4 or len(o[-1].split())<4): o[-1]=o[-1].rstrip()+' '+x.strip()
        else: o.append(x)
    return o
def cut(q,ans):
    """The answer as a list: words to say, or a number for a pause. The same for both voices."""
    A=[.35,(q,0),.9];ans=re.sub(r'\s*\[\[.*?\]\]','',ans)
    for p in re.split(r'\n\s*\n',ans):
        p=p.strip()
        if not p: continue
        h=re.match(r'\*\*(.+?):\*\*\s*',p)
        if h: A+=[.3,(h[1]+'.',0),.4];p=p[h.end():]
        p=re.sub(r'\s*\n\s*',' ',p.replace('**',''))
        p=re.sub(r'"((?:[^"\s]+\s){0,7}[^"\s]+)"(?!\s+'+REF+')',r'“\1”',p)
        for x in re.findall(r'"[^"]+"(?:\s+'+REF+r'\.?)?|[^"]+',p):
            x=x.strip()
            if not x or not re.search(r'\w',x): continue
            m=re.match(r'"([^"]+)"\s*('+REF+r')?\.?$',x)
            if m:
                A.append(.2)
                for s in join(re.findall(r'.+?[.!?:;](?=\s|$)|.+$',m[1])): A+=[(s.strip(),1),.2]
                if m[2]: A+=[.15,(m[2],2)]
                A.append(.4)
            else:
                for s in join(re.findall(r'.+?(?<!\b[A-Z])[.!?](?=\s+[A-Z“]|$)|.+$',x)): A+=[(s.strip(),0),.25]
        A.append(.35)
    return A+[.6]
def answers():
    """Every answer of the app: the ones kept in qa/corrections.json, and the ones that are only inside the app
    (app_answers.json, taken from the app's own files). An answer that is in both is read from corrections.json."""
    a=json.load(open(REPO+'/qa/corrections.json'))['items'];have={i['match'].strip() for i in a}
    return a+[i for i in json.load(open(HERE+'/app_answers.json'))['items'] if i['match'].strip() not in have]
class Reader:
    def __init__(s):
        from misaki import en,espeak
        from kokoro_onnx import Kokoro
        import sherpa_onnx as so
        s.g=en.G2P(trf=False,british=False,fallback=espeak.EspeakFallback(british=False))
        for l in open(HERE+'/names.txt'):
            if l.strip():
                w,p=l.strip().split(' ',1);p=p.replace(' ','')
                for k in (w,w.capitalize()): s.g.lexicon.golds[k]=p
        s.k=Kokoro(W+'/kokoro-v1.0.onnx',W+'/voices-v1.0.bin')
        w=W+'/sherpa-onnx-whisper-base.en/base.en-'
        s.e=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',num_threads=max(1,os.cpu_count()))
    def gen(s,t,v,sp):
        p,_=s.g(spoken(t));a,_=s.k.create(p,voice=VOICES[v],speed=sp,is_phonemes=True,trim=False);return np.asarray(a,np.float32)
    def hear(s,x):
        y=resample_poly(x,2,3).astype(np.float32);z=np.zeros(3200,np.float32);st=s.e.create_stream();st.accept_waveform(16000,np.concatenate([z,y,z]));s.e.decode_stream(st);return st.result.text.strip()
    def best(s,t,v,sp):
        top=(-1,None,'')
        for k in (1,.95,1.04):
            x=s.gen(t,v,sp*k);h=s.hear(x);r=difflib.SequenceMatcher(None,words(h),words(spoken(t))).ratio()
            if r>top[0]: top=(r,x,h)
            if r>.9: break
        return top
def words(t): return re.sub(r'[^a-z ]','',re.sub(r'\d+',' ',t.lower().replace('-',' '))).split()
def make(r,q,ans,v,out):
    A=[];say=[];at=[];t=0;low=[]
    for x in cut(q,ans):
        if isinstance(x,float): g=np.zeros(int(x*R),np.float32)
        else:
            score,g,h=r.best(x[0],v,(.96,.92,1.0)[x[1]]);k=np.where(abs(g)>.004)[0]
            if len(k): g=g[max(0,k[0]-400):k[-1]+1200]
            if score<.8: low.append([round(score,2),x[0],h])
            say.append(x[0]);at.append(int(t*1000/R))
        A.append(g);t+=len(g)
    w=out+'.wav';sf.write(w,np.concatenate(A),R)
    subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','highpass=f=60,acompressor=threshold=-20dB:ratio=1.8:attack=15:release=180,loudnorm=I=-17:TP=-2:LRA=8','-ar',str(R),'-ac','1','-c:a','aac','-b:a','48k','-movflags','+faststart',out],check=True);os.remove(w)
    return dict(ms=int(t*1000/R),say=say,at=at,low=low)
if __name__=='__main__':
    n,of=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3] if len(sys.argv)>3 else W+'/out';os.makedirs(out,exist_ok=True)
    items=answers();jobs=[]
    for i in items:
        m=mark(i['match'],i['answer']);have=REPO+f'/voices/{m}.json'
        done=json.load(open(have)) if os.path.exists(have) else {}
        jobs+=[(len(i['answer']),i,m,v) for v in VOICES if v not in done]
    # The long answers are shared out evenly, so all the computers finish at about the same time.
    jobs.sort(key=lambda j:-j[0]);mine=jobs[n::of]
    print(len(jobs),'to record,',len(mine),'here',flush=True)
    if mine:
        r=Reader()
        for _,i,m,v in mine:
            o=f'{out}/{v}-{m}'
            if os.path.exists(o+'.json'): continue
            d=make(r,i.get('title') or i['match'],i['answer'],v,o+'.m4a')
            json.dump(dict(q=i['match'],mark=m,voice=v,file=f'{v}-{m}.m4a',bytes=os.path.getsize(o+'.m4a'),**d),open(o+'.json','w'),ensure_ascii=False)
            print(v,m,d['ms']//1000,'s',len(d['low']),'unclear',i['match'],flush=True)
