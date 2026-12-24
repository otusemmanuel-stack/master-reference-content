"""Makes journeys/index.json. Every verse is copied from the app's own scripture files, never typed.
Raise V after any change, so every phone takes the new text. Then copy the file to the app (assets/journeys.json) too."""
import json, os
V = 2
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'scriptures')
load = lambda n: json.load(open(os.path.join(S, n), encoding='utf-8'))
EN = {**load('kjv_bible.json'), **load('lds_scriptures.json')}; FR = {**load('lsg_bible.json'), **load('lds_scriptures_fr.json')}
FRB = {'Genesis': 'Genèse', 'Alma': 'Alma', 'Hebrews': 'Hébreux', 'John': 'Jean', 'Luke': 'Luc', 'Matthew': 'Matthieu', 'Acts': 'Actes', 'Romans': 'Romains', 'Ephesians': 'Éphésiens', '2 Thessalonians': '2 Thessaloniciens', 'James': 'Jacques', '3 Nephi': '3 Néphi', 'Moroni': 'Moroni', 'D&C': 'Doctrine et Alliances', 'Amos': 'Amos', 'Joseph Smith-History': 'Joseph Smith, Histoire'}
ENB = {'D&C': 'Doctrine and Covenants', 'Joseph Smith-History': 'Joseph Smith\u2014History'}
# day: title, picture, (book, chapter, verse), lesson, before the verse, question, the answer in the app
J = [
 dict(id='jesus_christ', pic='sheep', en=('Discover Jesus Christ', 'His life and mission'), fr=('Découvrir Jésus-Christ', 'Sa vie et sa mission'), days=[
  ('cosmos', ('John', 17, 5), 'Was Jesus Christ Jehovah in the Old Testament?',
   ('Before He was born', 'In the premortal life, Jesus Christ was with God the Father. He is the Firstborn of the Father’s spirit children. He was foreordained to be our Savior and Redeemer. Under the direction of His Father, He created the earth.',
    'On the night before His Crucifixion, Jesus Christ prayed to His Father. He spoke of the glory They shared before the world was.', 'How does it strengthen my faith to know that He was foreordained to be my Savior?'),
   ('Avant sa naissance', 'Dans la vie prémortelle, Jésus-Christ était avec Dieu le Père. Il est le premier-né des enfants d’esprit du Père. Il a été préordonné pour être notre Sauveur et notre Rédempteur. Sous la direction de son Père, il a créé la terre.',
    'La veille de sa crucifixion, Jésus-Christ a prié son Père. Il a parlé de la gloire qu’ils partageaient avant que le monde soit.', 'En quoi cela fortifie-t-il ma foi de savoir qu’il a été préordonné pour être mon Sauveur ?')),
  ('manger', ('Luke', 2, 11), 'Was Jesus Christ Really Born of a Virgin?',
   ('His birth', 'Jesus Christ was born in Bethlehem. He is the Only Begotten Son of God in the flesh, and Mary was His mortal mother. There was no room for them in the inn, so Mary laid Him in a manger.',
    'That night an angel came to shepherds who were watching their sheep. The angel told them who this child was.', 'What does His humble birth teach me about Him?'),
   ('Sa naissance', 'Jésus-Christ est né à Bethléhem. Il est le Fils unique de Dieu dans la chair, et Marie était sa mère mortelle. Il n’y avait pas de place pour eux dans l’hôtellerie, alors Marie l’a couché dans une crèche.',
    'Cette nuit-là, un ange est venu vers des bergers qui gardaient leurs troupeaux. Il leur a dit qui était cet enfant.', 'Qu’est-ce que son humble naissance m’apprend sur lui ?')),
  ('stream', ('Matthew', 3, 15), 'Why is baptism by immersion needed?',
   ('His baptism', 'John the Baptist held the priesthood authority to baptize. Jesus Christ came to him at the Jordan River and was baptized by immersion. He was without sin, but He was baptized to fulfill all righteousness and to set the example for us.',
    'At first John did not want to baptize Him. He felt that he was the one who needed to be baptized. Jesus Christ told him why it had to be done.', 'What does His example teach me about obeying God?'),
   ('Son baptême', 'Jean-Baptiste détenait l’autorité de la prêtrise pour baptiser. Jésus-Christ est venu vers lui au Jourdain et a été baptisé par immersion. Il était sans péché, mais il a été baptisé pour accomplir toute justice et pour nous donner l’exemple.',
    'Au début, Jean ne voulait pas le baptiser. Il pensait que c’était lui qui avait besoin d’être baptisé. Jésus-Christ lui a dit pourquoi il le fallait.', 'Qu’est-ce que son exemple m’apprend sur l’obéissance à Dieu ?')),
  ('sheep', ('John', 13, 34), 'What roles does Jesus Christ fill in our salvation?',
   ('What He taught', 'During His earthly ministry, Jesus Christ taught His gospel. He taught us to love God and to love our neighbor. He healed the sick, raised the dead and forgave those who repented. He lived a perfect life and showed us the way.',
    'At the Last Supper, He gave His Apostles a new commandment.', 'Who can I love today the way He loves me?'),
   ('Ce qu’il a enseigné', 'Pendant son ministère terrestre, Jésus-Christ a enseigné son Évangile. Il nous a enseigné à aimer Dieu et à aimer notre prochain. Il a guéri les malades, ressuscité des morts et pardonné à ceux qui se repentaient. Il a vécu une vie parfaite et nous a montré le chemin.',
    'Lors de la dernière Cène, il a donné à ses apôtres un commandement nouveau.', 'Qui puis-je aimer aujourd’hui comme il m’aime ?')),
  ('olive', ('D&C', 19, 16), 'Did Christ Suffer for Our Sins in Gethsemane Before the Cross?',
   ('In Gethsemane', 'After the Last Supper, Jesus Christ went to the Garden of Gethsemane. There He took upon Himself the sins of the world. He finished His atoning sacrifice when He gave His life for us. Through His Atonement, we can repent and be cleansed from sin.',
    'Many years later, the Lord spoke of this suffering in a revelation given through the Prophet Joseph Smith.', 'What do I need to repent of, now that I know He suffered for me?'),
   ('À Gethsémané', 'Après la dernière Cène, Jésus-Christ est allé dans le jardin de Gethsémané. Là, il a pris sur lui les péchés du monde. Il a achevé son sacrifice expiatoire en donnant sa vie pour nous. Par son expiation, nous pouvons nous repentir et être purifiés du péché.',
    'Bien des années plus tard, le Seigneur a parlé de ces souffrances dans une révélation donnée par l’intermédiaire de Joseph Smith, le prophète.', 'De quoi ai-je besoin de me repentir, sachant qu’il a souffert pour moi ?')),
  ('tomb', ('Luke', 24, 39), 'Did Jesus Christ really rise physically from the dead? What is the evidence?',
   ('His Resurrection', 'On the third day, Jesus Christ was resurrected. His spirit was reunited with His perfected body of flesh and bones, never to be separated again. He overcame death. Because of Him, every person born on the earth will be resurrected.',
    'That evening the risen Lord appeared to His disciples. They were afraid and thought they had seen a spirit, so He said this to them.', 'Who do I hope to see again because Jesus Christ rose from the dead?'),
   ('Sa résurrection', 'Le troisième jour, Jésus-Christ est ressuscité. Son esprit a été réuni à son corps parfait de chair et d’os, pour ne plus jamais en être séparé. Il a vaincu la mort. Grâce à lui, toute personne née sur la terre ressuscitera.',
    'Ce soir-là, le Seigneur ressuscité est apparu à ses disciples. Ils avaient peur et croyaient voir un esprit. Il leur a donc dit ceci.', 'Qui ai-je l’espoir de revoir grâce à la résurrection de Jésus-Christ ?')),
  ('glory', ('Acts', 1, 11), 'What are the signs before the Second Coming?',
   ('He will come again', 'Forty days after His Resurrection, Jesus Christ ascended into heaven. He lives today. At His Second Coming, He will return to the earth in power and glory. He will reign personally upon the earth during the Millennium.',
    'His Apostles watched Him ascend. Two men in white apparel stood beside them and gave them this promise.', 'What can I do this week to prepare for His Second Coming?'),
   ('Il reviendra', 'Quarante jours après sa résurrection, Jésus-Christ est monté au ciel. Il vit aujourd’hui. Lors de sa seconde venue, il reviendra sur la terre avec puissance et gloire. Il régnera en personne sur la terre pendant le millénium.',
    'Ses apôtres le regardaient monter. Deux hommes vêtus de blanc se sont tenus près d’eux et leur ont fait cette promesse.', 'Que puis-je faire cette semaine pour me préparer à sa seconde venue ?')),
 ]),
 dict(id='godhead', pic='hills', en=('Understand the Godhead', 'The Father, the Son and the Holy Ghost'), fr=('Comprendre la Divinité', 'Le Père, le Fils et le Saint-Esprit'), days=[
  ('hills', ('Acts', 7, 55), 'What Is the Godhead?',
   ('Three separate beings', 'The Godhead is God the Eternal Father, His Son, Jesus Christ, and the Holy Ghost. They are three separate and distinct beings. They are perfectly united in purpose.',
    'Stephen was a faithful disciple in the early Church. Just before he was martyred for his testimony, he looked up and saw this.', 'How does it help me to know that the Father and the Son are two separate beings?'),
   ('Trois êtres distincts', 'La Divinité, c’est Dieu le Père éternel, son Fils, Jésus-Christ, et le Saint-Esprit. Ce sont trois êtres séparés et distincts. Ils sont parfaitement unis dans leur but.',
    'Étienne était un disciple fidèle de l’Église primitive. Juste avant de mourir en martyr pour son témoignage, il a levé les yeux et a vu ceci.', 'En quoi cela m’aide-t-il de savoir que le Père et le Fils sont deux êtres distincts ?')),
  ('sunrise', ('Romans', 8, 16), 'Is there a pre-mortal life? Where is that in the Bible?',
   ('Our Heavenly Father', 'God the Father is the Supreme Being and the Father of our spirits. We lived with Him in the premortal life. He knows each of us and loves us perfectly. We are His spirit sons and daughters.',
    'The Apostle Paul wrote to the Saints in Rome. He told them how a person can receive this witness.', 'How would I live today if I remembered that I am a child of God, with a divine nature?'),
   ('Notre Père céleste', 'Dieu le Père est l’Être suprême et le Père de notre esprit. Nous avons vécu avec lui dans la vie prémortelle. Il connaît chacun de nous et nous aime parfaitement. Nous sommes ses fils et ses filles d’esprit.',
    'L’apôtre Paul a écrit aux saints de Rome. Il leur a dit comment une personne peut recevoir ce témoignage.', 'Comment vivrais-je aujourd’hui si je me souvenais que je suis enfant de Dieu, de nature divine ?')),
  ('lamp', ('John', 3, 16), 'Is Jesus Christ the Literal Son of God?',
   ('His Son, Jesus Christ', 'Jesus Christ is the Firstborn of the Father in the spirit and the Only Begotten Son of God in the flesh. He did the will of the Father in all things. He is our Savior and Redeemer, and our Advocate with the Father.',
    'A ruler of the Jews named Nicodemus came to Jesus Christ by night to learn from Him. Jesus Christ taught him why He was sent.', 'What does this gift tell me about how much God loves me?'),
   ('Son Fils, Jésus-Christ', 'Jésus-Christ est le premier-né du Père en esprit et le Fils unique de Dieu dans la chair. Il a fait la volonté du Père en toutes choses. Il est notre Sauveur et notre Rédempteur, et notre avocat auprès du Père.',
    'Un chef des Juifs nommé Nicodème est venu de nuit vers Jésus-Christ pour apprendre de lui. Jésus-Christ lui a enseigné pourquoi il avait été envoyé.', 'Que me dit ce don sur la grandeur de l’amour de Dieu pour moi ?')),
  ('dove', ('John', 14, 26), 'Is the Holy Ghost a Person or Just an Influence?',
   ('The Holy Ghost', 'The Holy Ghost is the third member of the Godhead. He is a personage of spirit. He bears witness of the Father and the Son. He is the Comforter, He reveals the truth of all things, and He sanctifies those who repent.',
    'At the Last Supper, Jesus Christ prepared His Apostles for the time when He would leave them. He gave them this promise.', 'When have I felt the Holy Ghost teach me or comfort me?'),
   ('Le Saint-Esprit', 'Le Saint-Esprit est le troisième membre de la Divinité. Il est un personnage d’esprit. Il rend témoignage du Père et du Fils. Il est le Consolateur, il révèle la vérité de toutes choses et il sanctifie ceux qui se repentent.',
    'Lors de la dernière Cène, Jésus-Christ a préparé ses apôtres au moment où il les quitterait. Il leur a fait cette promesse.', 'Quand ai-je senti le Saint-Esprit m’enseigner ou me consoler ?')),
  ('flowers', ('D&C', 130, 22), 'Does God Have a Body? Understanding the Bible\'s Description of God.',
   ('In His image', 'We were created in the image of God. The Father and the Son have glorified, perfected bodies of flesh and bones. Our bodies are a sacred gift from God, and our spirit and body together make up our soul.',
    'The Prophet Joseph Smith taught this plainly in Ramus, Illinois.', 'How can I show God that I am thankful for my body?'),
   ('À son image', 'Nous avons été créés à l’image de Dieu. Le Père et le Fils ont un corps de chair et d’os glorifié et parfait. Notre corps est un don sacré de Dieu. Notre esprit et notre corps forment ensemble notre âme.',
    'Joseph Smith, le prophète, l’a enseigné clairement à Ramus, en Illinois.', 'Comment puis-je montrer à Dieu que je suis reconnaissant pour mon corps ?')),
  ('bridge', ('John', 17, 21), 'Are God and Christ separate beings? Didn\'t Christ say "I and my Father are one"?',
   ('How They are one', 'The Father, the Son and the Holy Ghost are one God. They are not one in person. They are one in purpose, in love and in doctrine. Their work is to bring to pass our immortality and eternal life.',
    'In His great Intercessory Prayer, Jesus Christ prayed for all who would believe in Him. He asked the Father to make them one in the same way.', 'With whom do I need to be more united, in my family or in my ward or branch?'),
   ('Comment ils sont un', 'Le Père, le Fils et le Saint-Esprit sont un seul Dieu. Ils ne sont pas une seule personne. Ils sont un dans leur but, dans leur amour et dans leur doctrine. Leur œuvre est de réaliser notre immortalité et notre vie éternelle.',
    'Dans sa grande prière d’intercession, Jésus-Christ a prié pour tous ceux qui croiraient en lui. Il a demandé au Père de les rendre un de la même manière.', 'Avec qui ai-je besoin d’être plus uni, dans ma famille, ma paroisse ou ma branche ?')),
  ('pray', ('3 Nephi', 18, 19), 'Why Pray to Heavenly Father Instead of Praying to Jesus Christ?',
   ('How we pray', 'We pray to our Heavenly Father in the name of Jesus Christ. The Holy Ghost helps us to know what to pray for. Through Him we receive personal revelation and answers to our prayers.',
    'After His Resurrection, the Savior ministered to the Nephites. He taught them how to pray.', 'What do I want to tell my Heavenly Father today?'),
   ('Comment nous prions', 'Nous prions notre Père céleste au nom de Jésus-Christ. Le Saint-Esprit nous aide à savoir quoi demander. Par lui, nous recevons la révélation personnelle et la réponse à nos prières.',
    'Après sa résurrection, le Sauveur a exercé son ministère parmi les Néphites. Il leur a enseigné comment prier.', 'Qu’est-ce que je veux dire à mon Père céleste aujourd’hui ?')),
 ]),
 dict(id='restoration', pic='grove', en=('Understand the Restoration', 'How the gospel was restored'), fr=('Comprendre le Rétablissement', 'Comment l’Évangile a été rétabli'), days=[
  ('rock', ('Ephesians', 2, 20), 'Did Jesus Christ Establish an Organized Church, or Is Personal Faith Enough?',
   ('His Church', 'During His earthly ministry, Jesus Christ taught His gospel and established His Church. He called and ordained twelve Apostles. He gave them priesthood authority to teach, to perform sacred ordinances such as baptism, and to lead His Church.',
    'The Apostle Paul wrote to the Saints in Ephesus. He told them on what foundation the Church is built.', 'Why do I need the Church of Jesus Christ in my life?'),
   ('Son Église', 'Pendant son ministère terrestre, Jésus-Christ a enseigné son Évangile et établi son Église. Il a appelé et ordonné douze apôtres. Il leur a donné l’autorité de la prêtrise pour enseigner, accomplir des ordonnances sacrées comme le baptême et diriger son Église.',
    'L’apôtre Paul a écrit aux saints d’Éphèse. Il leur a dit sur quel fondement l’Église est bâtie.', 'Pourquoi ai-je besoin de l’Église de Jésus-Christ dans ma vie ?')),
  ('candle', ('2 Thessalonians', 2, 3), 'Did Christ\'s Original Church Really Fall Away? What About His Promise?',
   ('What was lost', 'After the death of the Apostles, priesthood keys and authority were taken from the earth. The Church fell into apostasy, and true doctrine and ordinances were changed. This time is called the Great Apostasy. A restoration was needed.',
    'The Apostle Paul had already told the Saints in Thessalonica that this falling away would come before the Second Coming of Jesus Christ.', 'What would be missing from my life without prophets and priesthood authority?'),
   ('Ce qui a été perdu', 'Après la mort des apôtres, les clés et l’autorité de la prêtrise ont été retirées de la terre. L’Église est tombée dans l’apostasie, et la doctrine et les ordonnances ont été changées. Cette période s’appelle la Grande Apostasie. Un rétablissement était nécessaire.',
    'L’apôtre Paul avait déjà dit aux saints de Thessalonique que cette apostasie viendrait avant la seconde venue de Jésus-Christ.', 'Que manquerait-il à ma vie sans les prophètes et l’autorité de la prêtrise ?')),
  ('book', ('James', 1, 5), 'How Can I Pray and Receive a Personal Witness of the Truth?',
   ('A question for God', 'In 1820, Joseph Smith was fourteen years old. There was great religious excitement where he lived, and he wanted to know which church was right. He searched the scriptures for an answer.',
    'One day he read these words in the Epistle of James. They entered with great force into his heart, and he decided to ask God in prayer.', 'What question do I want to take to God?'),
   ('Une question pour Dieu', 'En 1820, Joseph Smith avait quatorze ans. Il y avait une grande agitation religieuse là où il vivait, et il voulait savoir quelle Église avait raison. Il a sondé les Écritures pour trouver une réponse.',
    'Un jour, il a lu ces paroles dans l’épître de Jacques. Elles sont entrées avec une grande force dans son cœur, et il a décidé d’interroger Dieu par la prière.', 'Quelle question ai-je envie de poser à Dieu ?')),
  ('grove', ('Joseph Smith-History', 1, 17), 'Did Joseph Smith Really See God the Father and Jesus Christ?',
   ('The First Vision', 'Joseph went to a grove of trees, now called the Sacred Grove, and knelt in prayer. God the Father and His Son, Jesus Christ, appeared to him. The Savior told him to join none of the churches. This was the First Vision, and with it the Restoration began.',
    'The power of darkness had tried to stop his prayer. Then a pillar of light descended upon him, and Joseph told what he saw.', 'What does the Holy Ghost help me feel when I read these words?'),
   ('La Première Vision', 'Joseph est allé dans un bosquet, appelé aujourd’hui le Bosquet sacré, et s’est agenouillé pour prier. Dieu le Père et son Fils, Jésus-Christ, lui sont apparus. Le Sauveur lui a dit de ne se joindre à aucune des Églises. C’était la Première Vision, et le Rétablissement a commencé.',
    'La puissance des ténèbres avait essayé d’arrêter sa prière. Puis une colonne de lumière est descendue sur lui, et Joseph a raconté ce qu’il a vu.', 'Que me fait ressentir le Saint-Esprit quand je lis ces paroles ?')),
  ('scroll', ('Moroni', 10, 4), 'Did Joseph Smith Really Translate the Book of Mormon by the Power of God?',
   ('Another witness', 'The angel Moroni directed Joseph Smith to an ancient record written on gold plates. Joseph translated it by the gift and power of God. It is the Book of Mormon: Another Testament of Jesus Christ, and it contains the fulness of the gospel.',
    'Moroni was the last Nephite prophet to write on the plates. He gave this promise to all who read the Book of Mormon.', 'Have I asked God about the Book of Mormon? What did I feel?'),
   ('Un autre témoin', 'L’ange Moroni a conduit Joseph Smith vers des annales anciennes écrites sur des plaques d’or. Joseph les a traduites par le don et le pouvoir de Dieu. C’est le Livre de Mormon, Un autre témoignage de Jésus-Christ. Il contient la plénitude de l’Évangile.',
    'Moroni a été le dernier prophète néphite à écrire sur les plaques. Il a fait cette promesse à tous ceux qui lisent le Livre de Mormon.', 'Ai-je interrogé Dieu au sujet du Livre de Mormon ? Qu’ai-je ressenti ?')),
  ('stream', ('D&C', 13, 1), 'Is the Melchizedek Priesthood Still on the Earth, and How Was It Restored?',
   ('The priesthood restored', 'On May 15, 1829, John the Baptist appeared as a resurrected being and conferred the Aaronic Priesthood upon Joseph Smith and Oliver Cowdery. Soon after, the Apostles Peter, James and John conferred the Melchizedek Priesthood upon them. Priesthood keys were on the earth again.',
    'John the Baptist laid his hands upon their heads and spoke these words.', 'How has the priesthood blessed me or my family?'),
   ('La prêtrise rétablie', 'Le 15 mai 1829, Jean-Baptiste est apparu, ressuscité, et a conféré la Prêtrise d’Aaron à Joseph Smith et à Oliver Cowdery. Peu après, les apôtres Pierre, Jacques et Jean leur ont conféré la Prêtrise de Melchisédek. Les clés de la prêtrise étaient de nouveau sur la terre.',
    'Jean-Baptiste a posé les mains sur leur tête et a prononcé ces paroles.', 'Comment la prêtrise a-t-elle été une bénédiction pour moi ou pour ma famille ?')),
  ('temple', ('Amos', 3, 7), 'Why Does God Still Call Living Prophets When We Already Have the Bible?',
   ('The Church today', 'On April 6, 1830, the Prophet Joseph Smith organized the restored Church of Jesus Christ. It is called The Church of Jesus Christ of Latter-day Saints. Jesus Christ is its head. He leads it today through a living prophet and apostles.',
    'Long ago, the prophet Amos taught how the Lord leads His people.', 'What has a living prophet taught that I can do this week?'),
   ('L’Église aujourd’hui', 'Le 6 avril 1830, Joseph Smith, le prophète, a organisé l’Église rétablie de Jésus-Christ. Elle s’appelle l’Église de Jésus-Christ des Saints des Derniers Jours. Jésus-Christ est à sa tête. Il la dirige aujourd’hui par l’intermédiaire d’un prophète vivant et d’apôtres vivants.',
    'Il y a longtemps, le prophète Amos a enseigné comment le Seigneur dirige son peuple.', 'Qu’est-ce qu’un prophète vivant a enseigné que je peux faire cette semaine ?')),
 ]),
]
# A question answered in a few days. day: title, picture, verse, what stands before it, what it teaches, its verses, what is not revealed.
# Sources: the scriptures and churchofjesuschrist.org only.
S = [
 dict(id='melchizedek', pic='star', section='priesthood_authority', en=('Who was Melchizedek?', 'He was the king of Salem and a great high priest of God. He led his people to repent, and there was peace in the land. He was a type of Jesus Christ.'),
  fr=('Qui était Melchisédek ?', 'Il était roi de Salem et un grand prêtre éminent de Dieu. Il a conduit son peuple au repentir, et la paix a régné dans le pays. Il était une figure de Jésus-Christ.'),
  source=('Guide to the Scriptures, “Melchizedek”', 'Guide des Écritures, « Melchisédek »', 'https://www.churchofjesuschrist.org/study/scriptures/gs/melchizedek?lang='),
  none=('The name of his father. Alma teaches only that Melchizedek reigned under him.', 'Le nom de son père. Alma enseigne seulement que Melchisédek a régné sous lui.'),
  clues=[
   ('He was a king and a priest. He blessed Abram, and Abram paid him tithes.', 'Il était roi et prêtre. Il a béni Abram, et Abram lui a payé la dîme.', 'Genesis 14:18–20', 'Genèse 14:18–20'),
   ('The Melchizedek Priesthood carries his name, because he was such a great high priest.', 'La Prêtrise de Melchisédek porte son nom, car il était un grand prêtre éminent.', 'Doctrine and Covenants 107:2–4', 'Doctrine et Alliances 107:2–4'),
   ('He preached repentance. His people repented, and he established peace in the land.', 'Il a prêché le repentir. Son peuple s’est repenti, et la paix a régné dans le pays.', 'Alma 13:17–18', 'Alma 13:17–18'),
   ('Jesus Christ is “a priest for ever after the order of Melchisedec.”', 'Jésus-Christ est « sacrificateur pour toujours selon l’ordre de Melchisédek ».', 'Hebrews 7:17', 'Hébreux 7:17')],
  days=[
   ('bread', ('Genesis', 14, 18),
    ('The king who met Abram', 'Abram had rescued his nephew Lot in battle. On his way home, this king came out to meet him.', 'Melchizedek was both a king and a priest of God. He blessed Abram, whose name was later changed to Abraham. Abram paid him tithes, one-tenth of all he possessed.', 'Genesis 14:19–20; Alma 13:15', 'Genesis does not say how Melchizedek received the priesthood. Other scriptures say more.'),
    ('Le roi venu vers Abram', 'Abram avait délivré son neveu Lot au combat. Sur le chemin du retour, ce roi est venu à sa rencontre.', 'Melchisédek était à la fois roi et prêtre de Dieu. Il a béni Abram, qui a reçu plus tard le nom d’Abraham. Abram lui a payé la dîme, le dixième de tout ce qu’il possédait.', 'Genèse 14:19–20 ; Alma 13:15', 'La Genèse ne dit pas comment Melchisédek a reçu la prêtrise. D’autres Écritures en disent davantage.')),
   ('lamp', ('D&C', 107, 2),
    ('His priesthood', 'The Lord gave this revelation on the priesthood through the Prophet Joseph Smith.', 'Before his day, it was called the Holy Priesthood, after the Order of the Son of God. The Church in ancient days used Melchizedek’s name so that the name of God would not be repeated too often. Abraham received the priesthood from Melchizedek.', 'Doctrine and Covenants 107:3–4; 84:14', 'Scripture does not name the person who ordained him.'),
    ('Sa prêtrise', 'Le Seigneur a donné cette révélation sur la prêtrise par l’intermédiaire de Joseph Smith, le prophète.', 'Avant son temps, elle s’appelait la Sainte Prêtrise selon l’ordre du Fils de Dieu. L’Église, dans les temps anciens, lui a donné le nom de Melchisédek pour ne pas répéter trop souvent le nom de Dieu. Abraham a reçu la prêtrise de Melchisédek.', 'Doctrine et Alliances 107:3–4 ; 84:14', 'Les Écritures ne nomment pas la personne qui l’a ordonné.')),
   ('hills', ('Alma', 13, 18),
    ('The people who repented', 'Alma called the people of Ammonihah to repentance. He told them about Melchizedek and his people.', 'The people of Salem had fallen into great wickedness. Melchizedek had mighty faith, held the high priesthood and preached repentance. They repented, and there was peace.', 'Alma 13:17–19', 'Scripture does not say how long he reigned, and it does not name his father.'),
    ('Le peuple qui s’est repenti', 'Alma appelait le peuple d’Ammonihah au repentir. Il lui a parlé de Melchisédek et de son peuple.', 'Le peuple de Salem était tombé dans une grande méchanceté. Melchisédek avait une grande foi, détenait la haute prêtrise et a prêché le repentir. Le peuple s’est repenti, et il y a eu la paix.', 'Alma 13:17–19', 'Les Écritures ne disent pas combien de temps il a régné et ne nomment pas son père.')),
   ('sunrise', ('Hebrews', 7, 17),
    ('A type of Jesus Christ', 'The Epistle to the Hebrews teaches that Jesus Christ fulfilled this old prophecy.', 'Melchizedek was a type of Jesus Christ, our King, our great High Priest and the Prince of Peace. Hebrews 7:3 says “without father, without mother”. The Joseph Smith Translation shows that these words speak of the priesthood, not of the man.', 'Alma 13:18; Isaiah 9:6; Joseph Smith Translation, Hebrews 7:3', 'Scripture does not describe his death.'),
    ('Une figure de Jésus-Christ', 'L’épître aux Hébreux enseigne que Jésus-Christ a accompli cette ancienne prophétie.', 'Melchisédek était une figure de Jésus-Christ, notre Roi, notre souverain sacrificateur et le Prince de la paix. Hébreux 7:3 dit « sans père, sans mère ». La traduction de Joseph Smith montre que ces mots parlent de la prêtrise, et non de l’homme.', 'Alma 13:18 ; Ésaïe 9:6 ; Traduction de Joseph Smith, Hébreux 7:3', 'Les Écritures ne décrivent pas sa mort.')),
  ]),
]
def verse(b, c, v):
    return dict(ref=f'{ENB.get(b, b)} {c}:{v}', refFr=f'{FRB[b]} {c}:{v}', key=f'{b} {c}:{v}', text=EN[b][str(c)][str(v)].strip(), textFr=FR[b][str(c)][str(v)].strip())
def day(d):
    pic, r, full, en, fr = d; k = ('title', 'lesson', 'lead', 'ask')
    return dict(pic=pic, full=full, verse=verse(*r), en=dict(zip(k, en)), fr=dict(zip(k, fr)))
out = dict(v=V, journeys=[dict(id=j['id'], pic=j['pic'], en=dict(title=j['en'][0], line=j['en'][1]), fr=dict(title=j['fr'][0], line=j['fr'][1]), days=[day(d) for d in j['days']]) for j in J])
def sday(d):
    pic, r, en, fr = d; k = ('title', 'lead', 'lesson', 'proof', 'ask')
    return dict(pic=pic, full='', verse=verse(*r), en=dict(zip(k, en)), fr=dict(zip(k, fr)))
out['searches'] = [dict(id=s['id'], pic=s['pic'], section=s['section'], url=s['source'][2],
    en=dict(title=s['en'][0], answer=s['en'][1], source=s['source'][0], none=s['none'][0], clues=[[c[0], c[2]] for c in s['clues']]),
    fr=dict(title=s['fr'][0], answer=s['fr'][1], source=s['source'][1], none=s['none'][1], clues=[[c[1], c[3]] for c in s['clues']]),
    days=[sday(d) for d in s['days']]) for s in S]
json.dump(out, open(os.path.join(H, '..', '..', 'journeys', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    for j in out['journeys'] + out['searches']:
        assert len(j['days']) in (4, 7)
        for d in j['days']: print(d['verse']['ref'], '|', d['verse']['text'], '\n   ', d['verse']['refFr'], '|', d['verse']['textFr'])
