import json,re,collections
L=json.load(open('/home/claude/master-reference-content/daily/en.json'))['stories']
# first match wins; each rule: words in the title (or @words in the verse) -> pictures that fit, best first
R=[
('atonement|broken heart|thy will','garden'),('resurrection','tomb'),('sacrament','bread'),('baptism|rebirth|newness','stream'),('book of mormon|scripture study|god\'s word|word of god|receiving the word|by every word','book candle scroll'),
('restoration|personal revelation','grove'),('continuing revelation|living prophet|sustaining|mysteries|covenant|promises','scroll rainbow'),('temple|sealing|eternal marriage|what is sacred|holiness|holy life|sanctif|reverence','temple'),
('priesthood|callings','key oil'),('good shepherd|my shepherd|each.*sheep','sheep'),('holy ghost|gentle(ness)?$|gentle spirit|gentle touch|peacemaker|comfort','dove lake'),('second coming|majesty|angels|rejoices over|things above|unseen|higher things','glory cosmos'),
('creation|plan of salvation|eternal perspective|divine identity|unchanging|eternal progression','cosmos hills'),('family|parent|hospitality|making room|community|good company|associations','home'),('hills','hills'),('deer|strength in the lord|gift of god\'s strength|strength through christ|to begin again|pressing|perseverance|endur|weary|finishing|difficulty|trials|courage|fear','hills rock sunrise'),
('straight|path|walking|walk |walk$|discipleship|direct|guidance|direction|purpose|your ways|agency|choosing what|consequences|choices','path compass'),('anchor|hope|steadfast|firm|building on|security|safety|refuge|protection|armor|doubt','rock boat'),
('testimony|witness|example|light be seen|lamp|light of christ|light$|light of truth|in the light|truth|sincere','lamp candle'),('waiting|patien|timing|long-suffering|time|brief|hasty|slow|nightfall','glass lake'),
('justice|partiality|favorit|judgment|integrity|honest(y)?$|upright|deceit|pretence|conscience|good name|example','scales'),('repent|forgiv|clean|chastity|pure|modesty|clear|sorrow|regret|redeemed|virtue|self-mastery|temptation|influences','snow stream'),
('reconcil|unity|enem|neighbor|friend|loyal|evil for evil|quarrel|anger','bridge'),('prayer|praying|silence|solitude|ask|boldness|request|listening|prayerful|fasting','pray candle'),('be still|quiet|peace|rest|calm|gossip|idle|trusting heart|trusting soul|sabbath','lake flowers'),
('tith|provision|enough|content|satisfied|daily|small and simple|consecrat|bread','wheat flowers'),('work|diligen|ant$|stewardship|talents|dependable|commitments|willing|useful|self-reliance|consecrated|best','hive wheat'),
('gratitude|thank|grateful|blessings|gener|giv|joy|good|fruit|rich|sacrifice of praise|simple things','basket wheat flowers'),('serv|service|charity|love|compassion|merc|kind|burden|weak|lift|vulnerable|selfless|mission|zion|soul|help','well bridge olive'),
('missionary','path'),('faith|trust|miracle|believ','seedling boat'),('humil|humble|meek|pride|soft heart|teach|learn|counsel|wisdom|understand|discern|instruction|correction|discipline|flesh, not|heart','olive seedling pray'),
('obed|command|kingdom|first place|doctrine','key path'),('new|begin|day|morning|early|year','sunrise'),('spiritual gifts|grace','basket stream'),('conversion|open','door'),('music|sing|words|speaking|answer','olive dove'),
]
FIX={20:'temple',21:'path',23:'cosmos',25:'path',26:'olive',28:'dove',29:'path',33:'key',35:'olive',42:'pray',43:'lamp',45:'basket',47:'home',49:'wheat',50:'temple',51:'glory',52:'glory',53:'basket',55:'flowers',56:'stream',57:'lamp',58:'bridge',59:'garden',64:'cosmos',67:'cosmos',69:'temple',75:'scroll',76:'lamp',77:'flowers',83:'seedling',84:'basket',85:'door',87:'seedling',92:'door',94:'wheat',96:'stream',97:'dove',99:'lamp',101:'hive',108:'book',110:'glass',117:'door',120:'scroll',121:'olive',123:'candle',125:'lamp',128:'temple',129:'snow',130:'lake',133:'rock',137:'lake',146:'glory',153:'door',166:'hills',171:'temple',172:'compass',175:'rainbow',176:'stream',215:'glass',219:'door',224:'hive',226:'wheat',229:'lake',231:'sunrise',233:'olive',251:'rainbow',253:'sunrise',257:'boat',259:'temple',263:'cosmos',271:'home',285:'sheep',291:'flowers',292:'sunrise',298:'hills',300:'candle',302:'sunrise',304:'boat',305:'garden',306:'rainbow',307:'flowers',309:'cosmos',315:'rock',318:'rainbow',323:'pray',329:'sheep',339:'hills',343:'tomb',350:'scroll',355:'glory',357:'basket',358:'sunrise',365:'rainbow',95:'sheep',160:'lake',90:'path',99:'candle',277:'glory',36:'temple',61:'dove',186:'vine',142:'vine',232:'vine',93:'pray',24:'rainbow',63:'rock',88:'well',48:'snow',60:'scroll',78:'scroll',109:'scroll',105:'temple',41:'temple',115:'temple',82:'sheep',86:'glass',79:'stream',65:'well',71:'glass',74:'boat',89:'boat',98:'rock',114:'home',12:'olive',44:'door',68:'dove',2:'pray',3:'basket',1:'seedling',7:'sunrise',8:'snow',5:'home',6:'well',10:'dove',11:'scales',13:'glass',14:'well',16:'key',17:'lake',19:'book',22:'hills',30:'cosmos',34:'hills',38:'rock',39:'well',46:'wheat',54:'rock',62:'olive',66:'scales',70:'basket',72:'rock',73:'well',81:'lamp',100:'hills',102:'snow',113:'well'}
FIX.update({15:'candle',18:'grove',155:'bridge',164:'cosmos',180:'dove',183:'boat',189:'pray',194:'home',201:'scales',209:'lamp',211:'rock',252:'pray',295:'sheep'})
last={}; out={}; miss=[]
N=len(L)
def far(k,p): return min(k-last.get(p,-99),99)
fixd=lambda k:FIX.get(k)
for k in range(1,N+1):
    t=L[str(k)]['theme'].lower().replace('’',"'")
    c=None
    if k in FIX and far(k,FIX[k])>1: c=FIX[k]
    else:
        cand=[]
        for rx,ps in R:
            if re.search(rx,t): cand+=[p.replace('oil','lamp') for p in ps.split() if p not in cand]
        if not cand: miss.append((k,t)); cand=['olive','flowers','sunrise']
        cand=cand[:6]; nx=FIX.get(k+1)
        ok=[p for p in cand if far(k,p)>5 and p!=nx and p!=FIX.get(k+2)]
        c=ok[0] if ok else max((p for p in cand+['olive','flowers','sunrise'] if p!=nx),key=lambda p:far(k,p))
    out[k]=c; last[c]=k
print('miss',miss)
bad=[k for k in range(2,N+1) if out[k]==out[k-1]]; print('repeat',bad, out[365]==out[1])
S={'adv1127':'basket','adv1128':'scroll','adv1129':'sunrise','adv1130':'candle','adv1201':'glory','adv1202':'flowers','adv1203':'home','adv1204':'dove','adv1205':'pray','adv1206':'manger','adv1207':'sunrise','adv1208':'path','adv1209':'cosmos','adv1210':'manger','adv1211':'glory','adv1212':'lake','adv1213':'hills','adv1214':'scroll','adv1215':'star','adv1216':'camels','adv1217':'star','adv1218':'compass','adv1219':'shoot','xmas20':'scroll','xmas21':'star','xmas22':'flowers','xmas23':'home','xmas24':'manger','xmas25':'glory','xmas26':'camels','adv1227':'temple','adv1228':'olive','adv1229':'garden','adv1230':'book','ny1231':'sunrise','ny0101':'stream','ny0102':'path','ny0103':'boat','e-7':'palm','e-6':'temple','e-5':'bridge','e-4':'flowers','e-3':'garden','e-2':'dove','e-1':'candle','e0':'tomb','e+1':'sunrise'}
import glob
print(collections.Counter(out.values()).most_common())
used=set(out.values())|set(S.values()); have={f.split('/')[-1][:-4] for f in glob.glob('art/*.png')}; have={'glass' if h=='time' else h for h in have}
print('unused',have-used,'missing',used-have)
json.dump({'v':1,'days':[out[k] for k in range(1,N+1)],'season':S},open('map.json','w'),separators=(',',':'))
print(' | '.join(f"{k} {L[str(k)]['theme'][:34]}={out[k]}" for k in out if k not in FIX))
