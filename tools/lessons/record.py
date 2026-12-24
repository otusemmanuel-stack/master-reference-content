"""Records the audio lessons with the Alba voice, from the live answers in qa/corrections.json.
Run: python3 record.py <part of the work, 0 or 1>   then   python3 publish.py
Needs: piper-tts, sherpa-onnx (for the listener that checks every sentence), ffmpeg. Change topics.py to add lessons.
A part whose answer has not changed is not recorded again: the file name carries a mark made from the words."""
import json,re,subprocess,sys,os,hashlib,difflib,numpy as np,soundfile as sf
from scipy.signal import resample_poly
HERE=os.path.dirname(os.path.abspath(__file__));REPO=os.path.join(HERE,'..','..');W=os.environ.get('LESSON_WORK','/home/claude/tts')
sys.path.insert(0,HERE)
from topics import TOPICS,AGAIN
from piper_tts import PiperVoice,SynthesisConfig
import sherpa_onnx as so
# How Alba must be shown some words, so she says them the way they are said in church.
NAMES={'Atonement':'Atoanment','atonement':'atoanment','Origen':'Orri-jen','Aurelian':'Aw-reelian','Hyrum':'Hy-rum','Cyprian':'Sipprian','Hijmans':'High-mans','Shechem':'Sheck-um','Telestial':'Till-estial','telestial':'till-estial','Keilah':'Key-eye-lah','live':'liv','Live':'Liv','Job':'Jobe','Nauvoo':'Naw-voo','Ephraim':'Eefrum','Manasseh':'Manassa','Caiaphas':'Kyafus','Philippi':'Philip-eye','Uchtdorf':'Ooktdorf','Dieter':'Deeter','Caesarea':'Sessa-reeya','Godhead':'God head','Scripture':'Scriptcher','Gethsemane':'Gethsemmany','Nephites':'Neefites','Nephi':'Neefye','Lehi':'Leehye','Melchizedek':'Melkizzerdeck','Cumorah':'Kuhmorah','Helaman':'Heelaman','Philemon':'Fileemun','Onesimus':'Oh-nessimus','Barnabas':'Barnabus','Abihu':'Abye-hoo','Ananias':'Ananighus','Moroni':'Mor-oh-nye','Lamanites':'Laymanites','Abinadi':'Abinnudye','Nicaea':'Nyseea','Nadab':'Naydab','Canaan':'Kaynen','Sodom':'Soddum','Levi':'Leevye','Aaronic':'Air-onnic','paraklētos':'para-klaytos','denieth':'deny-eth','AD':'Ay Dee','Helam':'Heelam','Lamanite':'Laymanite','Limhi':'Limhye','Didache':'Diddakay','Ænon':'Eenon','Emmaus':'Emmayus','Nebuchadnezzar':'Nebbuckadnezzer','Phebe':'Feebee','comest':'cummest','doeth':'doo-eth','Melchisedec':'Melkizzerdeck','Corianton':'Corry-anton','Shew':'Show','LORD':'Lord','GOD':'God','HOLINESS TO THE':'Holiness to the','Scriptures':'Scriptchers','Scriptural':'Scriptchural','Separate me':'Sepper-ate me','shew':'show','shewed':'showed'}
REF=r'(?:Articles of Faith|(?:[1-4] )?(?:Doctrine and Covenants|Joseph Smith-History|[A-Z][a-z]+)) \d+:\d+(?:[–-]\d+)?'
O={'1':'First','2':'Second','3':'Third','4':'Fourth'}
def ref(m):
    b,c,v,w=re.match(r'(.*) (\d+):(\d+)(?:[–-](\d+))?',m).groups();b=re.sub(r'^([1-4]) ',lambda k:O[k[1]]+' ',b).replace('-',' ')
    if b=='Doctrine and Covenants': b+=' section'
    if b=='Articles of Faith': return f'Articles of Faith, number {v}'
    return f"{b} {c}, verse{'s '+v+' to '+w if w else ' '+v}"
def year(m): return f"{ {'18':'eighteen','19':'nineteen','20':'twenty'}[m[1]]} {m[2] if int(m[2])>9 else 'oh '+m[2][1]}"
# 'Read' in the past sounds like 'red'. Add a line for each new one.
PAST=[('his home, read a promise','his home, red a promise'),('Nazareth and read from','Nazareth and red from'),('Abinadi read the','Abinadi red the'),('read with Revelation','red with Revelation'),('Read with Hebrews','Red with Hebrews')]
def spoken(t):
    for a,b in PAST:t=t.replace(a,b)
    t=re.sub(REF,lambda m:ref(m[0]),t);t=re.sub(r'\b(1[89])(\d\d)\b',year,t);t=re.sub(r'\s*(--|—)\s*',', ',t)
    for a,b in NAMES.items():t=re.sub(rf'\b{re.escape(a)}\b',b,t)
    return re.sub(r'[“”"*]','',t).replace('’',"'").strip()
def join(a):
    o=[]
    for x in a:
        if o and (len(x.split())<4 or len(o[-1].split())<4): o[-1]=o[-1].rstrip()+' '+x.strip()
        else: o.append(x)
    return o
V=PiperVoice.load(W+'/alba/en_GB-alba-medium.onnx');R=V.config.sample_rate
E=so.OfflineRecognizer.from_whisper(encoder=W+'/w/base.en-encoder.int8.onnx',decoder=W+'/w/base.en-decoder.int8.onnx',tokens=W+'/w/base.en-tokens.txt',num_threads=1)
def gen(t,s): return np.concatenate([c.audio_float_array for c in V.synthesize(t,SynthesisConfig(length_scale=1/s,noise_scale=.6,noise_w_scale=.75))]).astype(np.float32)
def words(t): return re.sub(r'[^a-z ]','',re.sub(r'\d+',' ',t.lower().replace('-',' '))).split()
def match(x,show):
    show=re.sub(REF,lambda m:ref(m[0]),show)
    y=resample_poly(x,320,441).astype(np.float32);z=np.zeros(3200,np.float32);s=E.create_stream();s.accept_waveform(16000,np.concatenate([z,y,z]));E.decode_stream(s)
    return difflib.SequenceMatcher(None,words(s.result.text),words(show)).ratio(),s.result.text.strip()
def best(show,speed):
    # Every sentence is listened to. If it was not clear, she reads it again, up to four times, and the clearest one is kept.
    top=(-1,None,'')
    for s in (speed,speed*.97,speed*1.02,speed*.94):
        g=gen(spoken(show),s);r,h=match(g,show)
        if r>top[0]: top=(r,g,h)
        if r>.985: break
    return top
def make(q,ans,out):
    A=[];cues=[];t=0;low=[]
    def sil(s):
        nonlocal t;A.append(np.zeros(int(s*R),np.float32));t+=s
    def say(show,speed=.93):
        nonlocal t;r,g,h=best(show,speed);k=np.where(abs(g)>.004)[0]
        if len(k):g=g[max(0,k[0]-400):k[-1]+900]
        if r<.86: low.append([round(r,2),show,h])
        cues.append([int(t*1000),show]);A.append(g);t+=len(g)/R
    sil(.4);say(q);sil(1.0)
    ans=re.sub(r'\s*\[\[.*?\]\]','',ans)
    for p in re.split(r'\n\s*\n',ans):
        p=p.strip()
        if not p:continue
        h=re.match(r'\*\*(.+?):\*\*\s*',p)
        if h: sil(.3);say(h[1]+'.');sil(.4);p=p[h.end():]
        p=p.replace('**','')
        p=re.sub(r'"((?:[^"\s]+\s){0,2}[^"\s]+)"(?!\s+'+REF+')',r'“\1”',p)
        for x in re.findall(r'"[^"]+"(?:\s+'+REF+r'\.?)?|[^"]+',p):
            x=x.strip()
            if not x or not re.search(r'\w',x): continue
            m=re.match(r'"([^"]+)"\s*('+REF+r')?\.?$',x)
            if m:
                sil(.25)
                for s in join(re.findall(r'.+?[.!?:;](?=\s|$)|.+$',m[1])): say(s.strip(),.9);sil(.22)
                if m[2]: sil(.2);say(m[2],1.0)
                sil(.45)
            else:
                for s in join(re.findall(r'.+?(?<!\b[A-Z])[.!?](?=\s+[A-Z“]|$)|.+$',x)): say(s.strip());sil(.3)
        sil(.4)
    sil(.6);w=out+'.wav';sf.write(w,np.concatenate(A),R)
    subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2:attack=15:release=180,loudnorm=I=-17:TP=-2:LRA=7','-ar','44100','-ac','1','-c:a','aac','-b:a','64k','-movflags','+faststart',out],check=True);os.remove(w)
    return dict(ms=int(t*1000),cues=cues,low=low)
if __name__=='__main__':
    live={i['match']:i['answer'] for i in json.load(open(REPO+'/qa/corrections.json'))['items']};n=0
    for sec,_,qs in TOPICS:
        for q in qs:
            n+=1
            if n%2!=int(sys.argv[1]): continue
            mark=hashlib.sha1((q+live[q]+AGAIN.get(q,'')).encode()).hexdigest()[:8];name=f'{sec}-{qs.index(q)+1}-{mark}';o=f'{W}/out/{name}'
            if os.path.exists(o+'.json'): continue
            r=make(q,live[q],o+'.m4a');json.dump(dict(q=q,file=name+'.m4a',**r),open(o+'.json','w'),ensure_ascii=False);print(name,r['ms']//1000,len(r['cues']),len(r['low']),flush=True)
