"""Makes journeys/index.json. Every verse is copied from the app's own scripture files, never typed.
Raise V after any change, so every phone takes the new text. Then copy the file to the app (assets/journeys.json) too."""
import json, os
V = 1
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'scriptures')
load = lambda n: json.load(open(os.path.join(S, n), encoding='utf-8'))
EN = {**load('kjv_bible.json'), **load('lds_scriptures.json')}; FR = {**load('lsg_bible.json'), **load('lds_scriptures_fr.json')}
FRB = {'John': 'Jean', 'Luke': 'Luc', 'Matthew': 'Matthieu', 'Acts': 'Actes', 'Romans': 'Romains', 'Ephesians': 'Éphésiens', '2 Thessalonians': '2 Thessaloniciens', 'James': 'Jacques', '3 Nephi': '3 Néphi', 'Moroni': 'Moroni', 'D&C': 'Doctrine et Alliances', 'Amos': 'Amos', 'Joseph Smith-History': 'Joseph Smith, Histoire'}
ENB = {'D&C': 'Doctrine and Covenants', 'Joseph Smith-History': 'Joseph Smith\u2014History'}
# day: title, picture, (book, chapter, verse), lesson, before the verse, question, the answer in the app
J = [
 dict(id='jesus_christ', pic='sheep', en=('Discover Jesus Christ', 'His life and mission'), fr=('Découvrir Jésus-Christ', 'Sa vie et sa mission'), days=[
  ('cosmos', ('John', 17, 5), 'Was Jesus Christ Jehovah in the Old Testament?',
   ('Before He was born', 'The life of Jesus Christ did not begin in Bethlehem. He lived with God the Father before the world was made. He was chosen there to be our Savior. Under the direction of His Father, He created the earth.',
    'On the night before He died, Jesus Christ prayed to His Father. He spoke of the glory They shared before the world was.', 'How does it help me to know that He was chosen to be my Savior before the world was made?'),
   ('Avant sa naissance', 'La vie de Jésus-Christ n’a pas commencé à Bethléhem. Il vivait avec Dieu le Père avant la création du monde. C’est là qu’il a été choisi pour être notre Sauveur. Sous la direction de son Père, il a créé la terre.',
    'La veille de sa mort, Jésus-Christ a prié son Père. Il a parlé de la gloire qu’ils partageaient avant que le monde soit.', 'En quoi cela m’aide-t-il de savoir qu’il a été choisi pour être mon Sauveur avant la création du monde ?')),
  ('manger', ('Luke', 2, 11), 'Was Jesus Christ Really Born of a Virgin?',
   ('His birth', 'Jesus Christ was born in Bethlehem. His mother was Mary, and His Father is God. There was no room for them in the inn, so Mary laid Him in a manger.',
    'That night an angel came to shepherds who were watching their sheep. The angel told them who this child was.', 'What does His humble birth teach me about Him?'),
   ('Sa naissance', 'Jésus-Christ est né à Bethléhem. Sa mère était Marie, et son Père est Dieu. Il n’y avait pas de place pour eux dans l’hôtellerie, alors Marie l’a couché dans une crèche.',
    'Cette nuit-là, un ange est venu vers des bergers qui gardaient leurs troupeaux. Il leur a dit qui était cet enfant.', 'Qu’est-ce que son humble naissance m’apprend sur lui ?')),
  ('stream', ('Matthew', 3, 15), 'Why is baptism by immersion needed?',
   ('His baptism', 'John the Baptist was baptizing people in the Jordan River. Then Jesus Christ came and asked to be baptized too. John felt that he was the one who needed it. Jesus Christ had no sins, but He obeyed God and showed us the way.',
    'John did not want to do it at first, so Jesus Christ told him why it had to be done.', 'What does His example teach me about obeying God?'),
   ('Son baptême', 'Jean-Baptiste baptisait dans le Jourdain. Jésus-Christ est venu et a demandé à être baptisé lui aussi. Jean pensait que c’était lui qui en avait besoin. Jésus-Christ était sans péché, mais il a obéi à Dieu et nous a montré le chemin.',
    'Au début, Jean ne voulait pas le faire. Jésus-Christ lui a donc dit pourquoi il le fallait.', 'Qu’est-ce que son exemple m’apprend sur l’obéissance à Dieu ?')),
  ('sheep', ('John', 13, 34), 'What roles does Jesus Christ fill in our salvation?',
   ('What He taught', 'Jesus Christ taught people to love God and to love one another. He healed the sick, fed the hungry and forgave those who repented. He lived everything that He taught.',
    'On His last evening with His Apostles, He gave them a new commandment.', 'Who can I love today the way He loves me?'),
   ('Ce qu’il a enseigné', 'Jésus-Christ a enseigné à aimer Dieu et à nous aimer les uns les autres. Il a guéri les malades, nourri ceux qui avaient faim et pardonné à ceux qui se repentaient. Il a vécu tout ce qu’il enseignait.',
    'Lors de sa dernière soirée avec ses apôtres, il leur a donné un commandement nouveau.', 'Qui puis-je aimer aujourd’hui comme il m’aime ?')),
  ('olive', ('D&C', 19, 16), 'Did Christ Suffer for Our Sins in Gethsemane Before the Cross?',
   ('In Gethsemane', 'After the Last Supper, Jesus Christ went to a garden called Gethsemane. There He suffered for the sins of all people. The next day He gave His life for us. He did this so that we can repent and be forgiven.',
    'Many years later, He spoke of this suffering in a revelation given to Joseph Smith.', 'What would I like to change, now that I know He suffered for me?'),
   ('À Gethsémané', 'Après la dernière Cène, Jésus-Christ est allé dans un jardin appelé Gethsémané. Là, il a souffert pour les péchés de tous. Le lendemain, il a donné sa vie pour nous. Il l’a fait pour que nous puissions nous repentir et être pardonnés.',
    'Bien des années plus tard, il a parlé de ces souffrances dans une révélation donnée à Joseph Smith.', 'Qu’est-ce que j’aimerais changer, sachant qu’il a souffert pour moi ?')),
  ('tomb', ('Luke', 24, 39), 'Did Jesus Christ really rise physically from the dead? What is the evidence?',
   ('His Resurrection', 'On the third day, Jesus Christ rose from the dead. His spirit and His body were joined again, and they will never be separated. Because of Him, every person who has ever lived will be resurrected.',
    'That evening He came to His disciples. They were afraid and thought they had seen a spirit, so He said this to them.', 'Who do I hope to see again because Jesus Christ rose from the dead?'),
   ('Sa résurrection', 'Le troisième jour, Jésus-Christ est ressuscité. Son esprit et son corps ont été réunis et ne seront plus jamais séparés. Grâce à lui, toute personne qui a vécu sur la terre ressuscitera.',
    'Ce soir-là, il est venu vers ses disciples. Ils avaient peur et croyaient voir un esprit. Il leur a donc dit ceci.', 'Qui ai-je l’espoir de revoir grâce à la résurrection de Jésus-Christ ?')),
  ('glory', ('Acts', 1, 11), 'What are the signs before the Second Coming?',
   ('He will come again', 'Forty days after His Resurrection, Jesus Christ went up to heaven. He lives today. One day He will come back to the earth in power and glory, and He will reign in peace.',
    'His Apostles watched Him go up. Two men in white clothing stood beside them and made this promise.', 'What can I do this week to be ready to meet Him?'),
   ('Il reviendra', 'Quarante jours après sa résurrection, Jésus-Christ est monté au ciel. Il vit aujourd’hui. Un jour, il reviendra sur la terre avec puissance et gloire, et il régnera dans la paix.',
    'Ses apôtres le regardaient monter. Deux hommes vêtus de blanc se sont tenus près d’eux et leur ont fait cette promesse.', 'Que puis-je faire cette semaine pour être prêt à le rencontrer ?')),
 ]),
 dict(id='godhead', pic='hills', en=('Understand the Godhead', 'The Father, the Son and the Holy Ghost'), fr=('Comprendre la Divinité', 'Le Père, le Fils et le Saint-Esprit'), days=[
  ('hills', ('Acts', 7, 55), 'What Is the Godhead?',
   ('Three separate beings', 'The Godhead is God the Father, His Son Jesus Christ, and the Holy Ghost. They are three separate beings. They are perfectly one in purpose and in love.',
    'Stephen was a faithful disciple in the early Church. Just before he was killed for his faith, he looked up and saw this.', 'How does it help me to know that the Father and the Son are two separate beings?'),
   ('Trois êtres distincts', 'La Divinité, c’est Dieu le Père, son Fils Jésus-Christ et le Saint-Esprit. Ce sont trois êtres distincts. Ils sont parfaitement un dans leur but et dans leur amour.',
    'Étienne était un disciple fidèle de l’Église primitive. Juste avant d’être tué pour sa foi, il a levé les yeux et a vu ceci.', 'En quoi cela m’aide-t-il de savoir que le Père et le Fils sont deux êtres distincts ?')),
  ('sunrise', ('Romans', 8, 16), 'Is there a pre-mortal life? Where is that in the Bible?',
   ('Our Heavenly Father', 'God is the Father of our spirits. We lived with Him before we were born. He knows each of us and loves us. We are His sons and daughters.',
    'Paul wrote to the Saints in Rome. He told them how a person can know this.', 'How would I live today if I remembered that I am a child of God?'),
   ('Notre Père céleste', 'Dieu est le Père de notre esprit. Nous avons vécu avec lui avant de naître. Il connaît chacun de nous et il nous aime. Nous sommes ses fils et ses filles.',
    'Paul a écrit aux saints de Rome. Il leur a dit comment une personne peut le savoir.', 'Comment vivrais-je aujourd’hui si je me souvenais que je suis enfant de Dieu ?')),
  ('lamp', ('John', 3, 16), 'Is Jesus Christ the Literal Son of God?',
   ('His Son, Jesus Christ', 'Jesus Christ is the Firstborn of the Father in the spirit. He is also the Only Begotten Son of God in the flesh. He did all that His Father asked of Him, and He is our Savior.',
    'A ruler of the Jews named Nicodemus came to Jesus Christ by night to learn from Him. Jesus Christ taught him why He was sent.', 'What does this gift tell me about how much God loves me?'),
   ('Son Fils, Jésus-Christ', 'Jésus-Christ est le Premier-né du Père en esprit. Il est aussi le Fils unique de Dieu dans la chair. Il a fait tout ce que son Père lui a demandé, et il est notre Sauveur.',
    'Un chef des Juifs nommé Nicodème est venu de nuit vers Jésus-Christ pour apprendre de lui. Jésus-Christ lui a enseigné pourquoi il avait été envoyé.', 'Que me dit ce don sur la grandeur de l’amour de Dieu pour moi ?')),
  ('dove', ('John', 14, 26), 'Is the Holy Ghost a Person or Just an Influence?',
   ('The Holy Ghost', 'The Holy Ghost is the third member of the Godhead. He is a personage of spirit, so He can speak to our hearts. He testifies of the Father and the Son. He teaches us truth and gives us comfort.',
    'Jesus Christ was about to leave His Apostles. He promised them that they would not be alone.', 'When have I felt the Holy Ghost teach me or comfort me?'),
   ('Le Saint-Esprit', 'Le Saint-Esprit est le troisième membre de la Divinité. Il est un personnage d’esprit, et il peut ainsi parler à notre cœur. Il témoigne du Père et du Fils. Il nous enseigne la vérité et nous console.',
    'Jésus-Christ allait quitter ses apôtres. Il leur a promis qu’ils ne seraient pas seuls.', 'Quand ai-je senti le Saint-Esprit m’enseigner ou me consoler ?')),
  ('flowers', ('D&C', 130, 22), 'Does God Have a Body? Understanding the Bible\'s Description of God.',
   ('In His image', 'We were created in the image of God. The Father and the Son have perfect bodies that will never die. Our own bodies are a gift from God, and they are sacred.',
    'The Prophet Joseph Smith taught this plainly.', 'How can I show God that I am thankful for my body?'),
   ('À son image', 'Nous avons été créés à l’image de Dieu. Le Père et le Fils ont un corps parfait qui ne mourra jamais. Notre propre corps est un don de Dieu, et il est sacré.',
    'Le prophète Joseph Smith l’a enseigné clairement.', 'Comment puis-je montrer à Dieu que je suis reconnaissant pour mon corps ?')),
  ('bridge', ('John', 17, 21), 'Are God and Christ separate beings? Didn\'t Christ say "I and my Father are one"?',
   ('How They are one', 'The Father, the Son and the Holy Ghost are one God. This does not mean that They are the same person. They have the same purpose, the same love and the same plan for us.',
    'Jesus Christ prayed for all who would believe in Him. He asked His Father to make them one in the same way.', 'With whom do I need to be more united, in my family or in my ward or branch?'),
   ('Comment ils sont un', 'Le Père, le Fils et le Saint-Esprit sont un seul Dieu. Cela ne veut pas dire qu’ils sont la même personne. Ils ont le même but, le même amour et le même plan pour nous.',
    'Jésus-Christ a prié pour tous ceux qui croiraient en lui. Il a demandé à son Père de les rendre un de la même manière.', 'Avec qui ai-je besoin d’être plus uni, dans ma famille, ma paroisse ou ma branche ?')),
  ('pray', ('3 Nephi', 18, 19), 'Why Pray to Heavenly Father Instead of Praying to Jesus Christ?',
   ('How we pray', 'We pray to our Heavenly Father, and we pray in the name of Jesus Christ. The Holy Ghost helps us to know what to pray for and to recognize the answer.',
    'After His Resurrection, Jesus Christ visited the people of Nephi. He taught them how to pray.', 'What do I want to tell my Heavenly Father today?'),
   ('Comment nous prions', 'Nous prions notre Père céleste, et nous prions au nom de Jésus-Christ. Le Saint-Esprit nous aide à savoir quoi demander et à reconnaître la réponse.',
    'Après sa résurrection, Jésus-Christ a rendu visite au peuple de Néphi. Il lui a enseigné comment prier.', 'Qu’est-ce que je veux dire à mon Père céleste aujourd’hui ?')),
 ]),
 dict(id='restoration', pic='grove', en=('Understand the Restoration', 'How the gospel was restored'), fr=('Comprendre le Rétablissement', 'Comment l’Évangile a été rétabli'), days=[
  ('rock', ('Ephesians', 2, 20), 'Did Jesus Christ Establish an Organized Church, or Is Personal Faith Enough?',
   ('His Church', 'When Jesus Christ lived on the earth, He organized His Church. He called twelve Apostles. He gave them authority to teach, to baptize and to lead His people.',
    'Paul wrote to the Saints in Ephesus and told them what the Church was built on.', 'Why do I need the Church of Jesus Christ in my life?'),
   ('Son Église', 'Quand Jésus-Christ vivait sur la terre, il a organisé son Église. Il a appelé douze apôtres. Il leur a donné l’autorité d’enseigner, de baptiser et de diriger son peuple.',
    'Paul a écrit aux saints d’Éphèse et leur a dit sur quoi l’Église était bâtie.', 'Pourquoi ai-je besoin de l’Église de Jésus-Christ dans ma vie ?')),
  ('candle', ('2 Thessalonians', 2, 3), 'Did Christ\'s Original Church Really Fall Away? What About His Promise?',
   ('What was lost', 'After the Apostles died, priesthood authority was taken from the earth. Some true teachings were changed or lost. This is called the Great Apostasy. Many people still loved God and did their best to follow Him.',
    'Paul had already told the Saints in Thessalonica that this would happen before Jesus Christ comes again.', 'What would be missing from my life without prophets and priesthood authority?'),
   ('Ce qui a été perdu', 'Après la mort des apôtres, l’autorité de la prêtrise a été retirée de la terre. Des enseignements vrais ont été changés ou perdus. C’est ce qu’on appelle la Grande Apostasie. Beaucoup de gens aimaient encore Dieu et faisaient de leur mieux pour le suivre.',
    'Paul avait déjà dit aux saints de Thessalonique que cela arriverait avant le retour de Jésus-Christ.', 'Que manquerait-il à ma vie sans les prophètes et l’autorité de la prêtrise ?')),
  ('book', ('James', 1, 5), 'How Can I Pray and Receive a Personal Witness of the Truth?',
   ('A question for God', 'In 1820, Joseph Smith was fourteen years old. He wanted to know which church was right, but people gave him different answers. So he turned to the Bible.',
    'One day he read these words of James. They went deep into his heart, and he decided to ask God.', 'What question do I want to take to God?'),
   ('Une question pour Dieu', 'En 1820, Joseph Smith avait quatorze ans. Il voulait savoir quelle Église avait raison, mais chacun lui donnait une réponse différente. Il s’est donc tourné vers la Bible.',
    'Un jour, il a lu ces paroles de Jacques. Elles ont pénétré son cœur, et il a décidé d’interroger Dieu.', 'Quelle question ai-je envie de poser à Dieu ?')),
  ('grove', ('Joseph Smith-History', 1, 17), 'Did Joseph Smith Really See God the Father and Jesus Christ?',
   ('The First Vision', 'Joseph went to a grove of trees to pray. God the Father and His Son Jesus Christ appeared to him. Jesus Christ told him to join none of the churches.',
    'A dark power had tried to stop his prayer. Then a pillar of light came down, and Joseph told what he saw.', 'How do I feel when I read these words?'),
   ('La Première Vision', 'Joseph est allé prier dans un bosquet. Dieu le Père et son Fils Jésus-Christ lui sont apparus. Jésus-Christ lui a dit de ne se joindre à aucune des Églises.',
    'Une puissance des ténèbres avait essayé d’arrêter sa prière. Puis une colonne de lumière est descendue, et Joseph a raconté ce qu’il a vu.', 'Que ressens-je en lisant ces mots ?')),
  ('scroll', ('Moroni', 10, 4), 'Did Joseph Smith Really Translate the Book of Mormon by the Power of God?',
   ('Another witness', 'An angel named Moroni showed Joseph an ancient record written on gold plates. Joseph translated it by the gift and power of God. It is the Book of Mormon, another testament of Jesus Christ.',
    'Moroni was the last to write on the plates. He made this promise to everyone who reads the book.', 'Have I asked God about the Book of Mormon? What did I feel?'),
   ('Un autre témoin', 'Un ange nommé Moroni a montré à Joseph des annales anciennes écrites sur des plaques d’or. Joseph les a traduites par le don et le pouvoir de Dieu. C’est le Livre de Mormon, un autre témoignage de Jésus-Christ.',
    'Moroni a été le dernier à écrire sur les plaques. Il a fait cette promesse à tous ceux qui lisent le livre.', 'Ai-je interrogé Dieu au sujet du Livre de Mormon ? Qu’ai-je ressenti ?')),
  ('stream', ('D&C', 13, 1), 'Is the Melchizedek Priesthood Still on the Earth, and How Was It Restored?',
   ('The priesthood restored', 'In May 1829, John the Baptist appeared to Joseph Smith and Oliver Cowdery and conferred the Aaronic Priesthood on them. Later, Peter, James and John conferred the Melchizedek Priesthood on them.',
    'John the Baptist laid his hands on their heads and said these words.', 'How has the priesthood blessed me or my family?'),
   ('La prêtrise rétablie', 'En mai 1829, Jean-Baptiste est apparu à Joseph Smith et à Oliver Cowdery et leur a conféré la Prêtrise d’Aaron. Plus tard, Pierre, Jacques et Jean leur ont conféré la Prêtrise de Melchisédek.',
    'Jean-Baptiste a posé les mains sur leur tête et a dit ces paroles.', 'Comment la prêtrise a-t-elle été une bénédiction pour moi ou pour ma famille ?')),
  ('temple', ('Amos', 3, 7), 'Why Does God Still Call Living Prophets When We Already Have the Bible?',
   ('The Church today', 'On April 6, 1830, the Church of Jesus Christ was organized again on the earth. Today a living prophet and living apostles lead it. Jesus Christ stands at its head.',
    'Long ago, the prophet Amos taught how God leads His people.', 'What has a living prophet taught that I can do this week?'),
   ('L’Église aujourd’hui', 'Le 6 avril 1830, l’Église de Jésus-Christ a été organisée de nouveau sur la terre. Aujourd’hui, un prophète vivant et des apôtres vivants la dirigent. Jésus-Christ est à sa tête.',
    'Il y a longtemps, le prophète Amos a enseigné comment Dieu dirige son peuple.', 'Qu’est-ce qu’un prophète vivant a enseigné que je peux faire cette semaine ?')),
 ]),
]
def verse(b, c, v):
    return dict(ref=f'{ENB.get(b, b)} {c}:{v}', refFr=f'{FRB[b]} {c}:{v}', key=f'{b} {c}:{v}', text=EN[b][str(c)][str(v)].strip(), textFr=FR[b][str(c)][str(v)].strip())
def day(d):
    pic, r, full, en, fr = d; k = ('title', 'lesson', 'lead', 'ask')
    return dict(pic=pic, full=full, verse=verse(*r), en=dict(zip(k, en)), fr=dict(zip(k, fr)))
out = dict(v=V, journeys=[dict(id=j['id'], pic=j['pic'], en=dict(title=j['en'][0], line=j['en'][1]), fr=dict(title=j['fr'][0], line=j['fr'][1]), days=[day(d) for d in j['days']]) for j in J])
json.dump(out, open(os.path.join(H, '..', '..', 'journeys', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    for j in out['journeys']:
        assert len(j['days']) == 7
        for d in j['days']: print(d['verse']['ref'], '|', d['verse']['text'], '\n   ', d['verse']['refFr'], '|', d['verse']['textFr'])
