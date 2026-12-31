"""Makes journeys/index.json. Every verse is copied from the app's own scripture files, never typed.
Raise V after any change, so every phone takes the new text. Then copy the file to the app (assets/journeys.json) too."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import easter
# The Easter journey comes by itself (easter.py): the number goes up by one when it comes, and by one after Easter.
V = 8 + easter.phase()
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'scriptures')
load = lambda n: json.load(open(os.path.join(S, n), encoding='utf-8'))
EN = {**load('kjv_bible.json'), **load('lds_scriptures.json')}; FR = {**load('lsg_bible.json'), **load('lds_scriptures_fr.json')}
FRB = {'Zechariah': 'Zacharie', '1 Peter': '1 Pierre', 'Philippians': 'Philippiens', '2 Corinthians': '2 Corinthiens', 'Helaman': 'Hélaman', 'Genesis': 'Genèse', 'Exodus': 'Exode', 'Psalms': 'Psaume', 'Isaiah': 'Ésaïe', '1 Corinthians': '1 Corinthiens', '1 Nephi': '1 Néphi', '2 Nephi': '2 Néphi', 'Mosiah': 'Mosiah', 'Ether': 'Éther', 'Moses': 'Moïse', 'Alma': 'Alma', 'Hebrews': 'Hébreux', 'John': 'Jean', 'Luke': 'Luc', 'Matthew': 'Matthieu', 'Acts': 'Actes', 'Romans': 'Romains', 'Ephesians': 'Éphésiens', '2 Thessalonians': '2 Thessaloniciens', 'James': 'Jacques', '3 Nephi': '3 Néphi', 'Moroni': 'Moroni', 'D&C': 'Doctrine et Alliances', 'Amos': 'Amos', 'Joseph Smith-History': 'Joseph Smith, Histoire'}
ENB = {'Psalms': 'Psalm', 'D&C': 'Doctrine and Covenants', 'Joseph Smith-History': 'Joseph Smith\u2014History'}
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
 dict(id='book_of_mormon', pic='scroll', en=('Know the Book of Mormon', 'Another Testament of Jesus Christ'), fr=('Connaître le Livre de Mormon', 'Un autre témoignage de Jésus-Christ'), days=[
  ('book', ('2 Nephi', 25, 26), 'Is the Book of Mormon Another Witness of Jesus Christ Alongside the Bible?',
   ('Another Testament of Jesus Christ', 'The Book of Mormon is a volume of holy scripture comparable to the Bible. Ancient prophets wrote it by the spirit of prophecy and revelation. It contains the fulness of the everlasting gospel. Its title page says why it was written: to convince all people that Jesus is the Christ.',
    'Nephi was one of the first prophets to write in the Book of Mormon. He told us why he and his people wrote.', 'What do I hope to learn about Jesus Christ from the Book of Mormon?'),
   ('Un autre témoignage de Jésus-Christ', 'Le Livre de Mormon est un volume d’Écritures saintes comparable à la Bible. Des prophètes d’autrefois l’ont écrit par l’esprit de prophétie et de révélation. Il contient la plénitude de l’Évangile éternel. Sa page de titre dit pourquoi il a été écrit : convaincre tous les hommes que Jésus est le Christ.',
    'Néphi est l’un des premiers prophètes à avoir écrit dans le Livre de Mormon. Il nous a dit pourquoi lui et son peuple écrivaient.', 'Qu’est-ce que j’espère apprendre sur Jésus-Christ dans le Livre de Mormon ?')),
  ('palm', ('1 Nephi', 3, 7), 'Why does God give commandments?',
   ('A family led by the Lord', 'About 600 years before the birth of Jesus Christ, the Lord commanded the prophet Lehi to take his family and leave Jerusalem. The Lord led them through the wilderness and across the sea to a promised land in the Americas.',
    'Before they crossed the sea, the Lord commanded Lehi’s sons to go back to Jerusalem for the plates of brass. These plates held the scriptures. Nephi gave his father this answer.', 'What has the Lord commanded me to do that seems hard right now?'),
   ('Une famille conduite par le Seigneur', 'Environ 600 ans avant la naissance de Jésus-Christ, le Seigneur a commandé au prophète Léhi de prendre sa famille et de quitter Jérusalem. Le Seigneur les a conduits à travers le désert, puis de l’autre côté de la mer, vers une terre de promission en Amérique.',
    'Avant la traversée, le Seigneur a commandé aux fils de Léhi de retourner à Jérusalem chercher les plaques d’airain. Ces plaques contenaient les Écritures. Néphi a donné cette réponse à son père.', 'Qu’est-ce que le Seigneur m’a commandé de faire et qui me semble difficile en ce moment ?')),
  ('olive', ('Mosiah', 3, 17), 'What Is the Atonement of Jesus Christ?',
   ('King Benjamin’s address', 'King Benjamin was a prophet and a righteous king who served his people. Near the end of his life, he gathered them at the temple. He taught them about the Atonement of Jesus Christ. The people believed him and entered into a covenant with God to do His will.',
    'An angel of God had taught King Benjamin about the Savior, more than one hundred years before the Savior was born. The angel spoke these words.', 'How has the Atonement of Jesus Christ helped me?'),
   ('Le discours du roi Benjamin', 'Le roi Benjamin était un prophète et un roi juste qui servait son peuple. Vers la fin de sa vie, il l’a rassemblé près du temple. Il lui a enseigné l’expiation de Jésus-Christ. Le peuple a cru et a fait alliance avec Dieu de faire sa volonté.',
    'Un ange de Dieu avait instruit le roi Benjamin au sujet du Sauveur, plus de cent ans avant la naissance du Sauveur. L’ange a prononcé ces paroles.', 'En quoi l’expiation de Jésus-Christ m’a-t-elle aidé ?')),
  ('seedling', ('Alma', 32, 21), 'How is faith different from belief?',
   ('Faith like a seed', 'Alma the Younger once fought against the Church. He repented, was forgiven through Jesus Christ, and spent his life preaching the gospel. He compared the word of God to a seed. When we plant it in our heart and nourish it, our faith grows.',
    'Alma taught a group of poor people among the Zoramites who had been cast out of their places of worship. He told them what faith is.', 'What can I do this week to nourish my faith in Jesus Christ?'),
   ('La foi comme une semence', 'Alma le Jeune avait combattu l’Église. Il s’est repenti, a été pardonné grâce à Jésus-Christ, et a passé sa vie à prêcher l’Évangile. Il a comparé la parole de Dieu à une semence. Quand nous la plantons dans notre cœur et la nourrissons, notre foi grandit.',
    'Alma a instruit un groupe de pauvres parmi les Zoramites, qui avaient été chassés de leurs lieux de culte. Il leur a dit ce qu’est la foi.', 'Que puis-je faire cette semaine pour nourrir ma foi en Jésus-Christ ?')),
  ('glory', ('3 Nephi', 11, 10), 'Did Jesus Christ Really Appear to People in the Americas? Why Is There No Historical Record?',
   ('The Savior’s visit', 'The most important event in the Book of Mormon is the personal ministry of the Lord Jesus Christ among the Nephites soon after His Resurrection. He taught His gospel, healed the sick, blessed the children, gave the sacrament and called twelve disciples.',
    'A great multitude was gathered at the temple in the land Bountiful. They heard the voice of the Father introduce His Beloved Son. Then the Savior came down out of heaven, stood among them and spoke.', 'What would I say to the Savior if I had been there?'),
   ('La visite du Sauveur', 'L’événement le plus important du Livre de Mormon est le ministère personnel du Seigneur Jésus-Christ parmi les Néphites peu après sa résurrection. Il a enseigné son Évangile, guéri les malades, béni les enfants, donné la Sainte-Cène et appelé douze disciples.',
    'Une grande multitude était rassemblée près du temple, au pays d’Abondance. Elle a entendu la voix du Père présenter son Fils bien-aimé. Puis le Sauveur est descendu du ciel, s’est tenu au milieu d’elle et a parlé.', 'Que dirais-je au Sauveur si j’avais été là ?')),
  ('candle', ('Ether', 12, 27), 'Overcoming the Natural Man: How Does Christ Change Our Nature?',
   ('Mormon and Moroni', 'Mormon was a prophet and historian. He abridged the records of his people on gold plates, and the book carries his name. His son Moroni finished the record after his people were destroyed. He hid up the plates so they could come forth in the latter days.',
    'Moroni worried that people would mock his weakness in writing. The Lord gave him this answer.', 'What weakness do I want to bring to the Lord?'),
   ('Mormon et Moroni', 'Mormon était un prophète et un historien. Il a abrégé les annales de son peuple sur des plaques d’or, et le livre porte son nom. Son fils Moroni a terminé les annales après la destruction de son peuple. Il a caché les plaques pour qu’elles paraissent dans les derniers jours.',
    'Moroni craignait que l’on se moque de sa faiblesse à écrire. Le Seigneur lui a donné cette réponse.', 'Quelle faiblesse ai-je envie d’apporter au Seigneur ?')),
  ('pray', ('Moroni', 10, 5), 'How Can I Pray and Receive a Personal Witness of the Truth?',
   ('Know for yourself', 'Each of us can know that the Book of Mormon is the word of God. We read it, we ponder it, and we ask our Heavenly Father in the name of Jesus Christ. When we know the book is true, we also know that Joseph Smith was a prophet and that Jesus Christ has restored His Church.',
    'Moroni invited us to ask God with a sincere heart, with real intent, having faith in Christ. Then he made this promise.', 'Will I read a few verses today and ask God if they are true?'),
   ('Savoir par soi-même', 'Chacun de nous peut savoir que le Livre de Mormon est la parole de Dieu. Nous le lisons, nous le méditons et nous interrogeons notre Père céleste au nom de Jésus-Christ. Quand nous savons que le livre est vrai, nous savons aussi que Joseph Smith était un prophète et que Jésus-Christ a rétabli son Église.',
    'Moroni nous a invités à interroger Dieu avec un cœur sincère, avec une intention réelle, ayant foi au Christ. Puis il a fait cette promesse.', 'Vais-je lire quelques versets aujourd’hui et demander à Dieu s’ils sont vrais ?')),
 ]),
 dict(id='temple', pic='temple', en=('Learn about the Temple', 'The house of the Lord'), fr=('Découvrir le temple', 'La maison du Seigneur'), days=[
  ('temple', ('Isaiah', 2, 3), 'What Happens Inside Temples, and Why Are the Ordinances Sacred?',
   ('The house of the Lord', 'The temple is the house of the Lord. It points us to our Savior, Jesus Christ. In the temple we take part in sacred ordinances and make covenants with our Heavenly Father. They prepare us to return to His presence and to be sealed together as families for eternity.',
    'The prophet Isaiah saw the last days. He saw people from all nations going to the house of the Lord.', 'What would I like to learn from the Lord in His house?'),
   ('La maison du Seigneur', 'Le temple est la maison du Seigneur. Il nous oriente vers notre Sauveur, Jésus-Christ. Au temple, nous participons à des ordonnances sacrées et faisons alliance avec notre Père céleste. Elles nous préparent à retourner en sa présence et à être scellés en famille pour l’éternité.',
    'Le prophète Ésaïe a vu les derniers jours. Il a vu des gens de toutes les nations aller à la maison du Seigneur.', 'Qu’aimerais-je apprendre du Seigneur dans sa maison ?')),
  ('lamp', ('Exodus', 25, 8), 'Are Temples a Modern Idea, or Do They Appear Throughout Scripture?',
   ('Temples in ancient times', 'Throughout history, the Lord has commanded His people to build temples. Moses and the children of Israel built the tabernacle and carried it through the wilderness. King Solomon built a temple in Jerusalem. In the Book of Mormon, Nephi built a temple like Solomon’s.',
    'The children of Israel had just come out of Egypt. The Lord spoke to Moses on Mount Sinai and gave him this commandment.', 'Why does the Lord want a holy place among His people?'),
   ('Les temples d’autrefois', 'Tout au long de l’histoire, le Seigneur a commandé à son peuple de construire des temples. Moïse et les enfants d’Israël ont construit le tabernacle et l’ont transporté dans le désert. Le roi Salomon a construit un temple à Jérusalem. Dans le Livre de Mormon, Néphi a construit un temple semblable à celui de Salomon.',
    'Les enfants d’Israël venaient de sortir d’Égypte. Le Seigneur a parlé à Moïse sur le mont Sinaï et lui a donné ce commandement.', 'Pourquoi le Seigneur veut-il un lieu saint au milieu de son peuple ?')),
  ('sunrise', ('D&C', 110, 7), 'What Was the Kirtland Temple, and What Happened There?',
   ('Temples in our day', 'The Saints built the first temple of this dispensation in Kirtland, Ohio. It was dedicated on March 27, 1836. One week later, the Savior appeared there to Joseph Smith and Oliver Cowdery. Then Moses, Elias and Elijah came and committed priesthood keys to them.',
    'The Lord stood before them in the temple. He told them that their sins were forgiven, and then He spoke of His house.', 'How does it help me to know that the Savior accepted this house?'),
   ('Les temples à notre époque', 'Les saints ont construit le premier temple de cette dispensation à Kirtland, en Ohio. Il a été consacré le 27 mars 1836. Une semaine plus tard, le Sauveur y est apparu à Joseph Smith et à Oliver Cowdery. Puis Moïse, Élias et Élie sont venus leur remettre des clés de la prêtrise.',
    'Le Seigneur se tenait devant eux dans le temple. Il leur a dit que leurs péchés étaient pardonnés, puis il a parlé de sa maison.', 'En quoi cela m’aide-t-il de savoir que le Sauveur a accepté cette maison ?')),
  ('door', ('D&C', 84, 20), 'What Covenants Do Members Make in the Temple, and Why Are They Kept Sacred?',
   ('The endowment', 'The word endowment means a gift. In this ordinance, members covenant to keep the law of obedience, the law of sacrifice, the law of the gospel of Jesus Christ, the law of chastity and the law of consecration. The covenants, ordinances and symbols of the temple are sacred, so the symbols are not discussed outside the temple.',
    'The Lord gave this revelation on the priesthood through the Prophet Joseph Smith.', 'Which of these laws can I live better today?'),
   ('La dotation', 'Le mot dotation signifie don. Dans cette ordonnance, les membres font alliance de respecter la loi d’obéissance, la loi de sacrifice, la loi de l’Évangile de Jésus-Christ, la loi de chasteté et la loi de consécration. Les alliances, les ordonnances et les symboles du temple sont sacrés. C’est pourquoi on ne parle pas des symboles en dehors du temple.',
    'Le Seigneur a donné cette révélation sur la prêtrise par l’intermédiaire de Joseph Smith, le prophète.', 'Laquelle de ces lois puis-je mieux vivre aujourd’hui ?')),
  ('home', ('Matthew', 16, 19), 'Does the Bible Support the Doctrine That Families Can Be Together Forever?',
   ('Families sealed forever', 'In the temple, a man and a woman are sealed as husband and wife for time and all eternity. Children can be sealed to their parents. This is done by the sealing power of the priesthood. As we keep our covenants, our family can be together forever.',
    'Jesus Christ promised this sealing power to the Apostle Peter.', 'What can I do this week to strengthen my family?'),
   ('Des familles scellées à jamais', 'Au temple, un homme et une femme sont scellés comme mari et femme pour le temps et pour toute l’éternité. Les enfants peuvent être scellés à leurs parents. Cela se fait par le pouvoir de scellement de la prêtrise. Si nous respectons nos alliances, notre famille peut être unie à jamais.',
    'Jésus-Christ a promis ce pouvoir de scellement à l’apôtre Pierre.', 'Que puis-je faire cette semaine pour fortifier ma famille ?')),
  ('bridge', ('1 Corinthians', 15, 29), 'Can the Dead Receive the Gospel? Understanding Salvation in the Spirit World',
   ('Ordinances for our ancestors', 'Many of our ancestors died without being baptized by priesthood authority. In the temple, we receive the ordinances in their behalf, beginning with baptism. In the spirit world they are taught the gospel, and they are free to accept or not accept what has been done for them.',
    'Some of the Saints in Corinth were saying that there is no resurrection. The Apostle Paul reminded them of a practice they knew.', 'Which of my ancestors do I want to learn about?'),
   ('Des ordonnances pour nos ancêtres', 'Beaucoup de nos ancêtres sont morts sans avoir été baptisés par l’autorité de la prêtrise. Au temple, nous recevons les ordonnances en leur faveur, en commençant par le baptême. Dans le monde des esprits, l’Évangile leur est enseigné, et ils sont libres d’accepter ou non ce qui a été fait pour eux.',
    'Certains saints de Corinthe disaient qu’il n’y a pas de résurrection. L’apôtre Paul leur a rappelé une pratique qu’ils connaissaient.', 'Lequel de mes ancêtres ai-je envie de mieux connaître ?')),
  ('path', ('Psalms', 24, 4), 'Why Are Temples Not Open to Everyone After Dedication?',
   ('Prepare to enter', 'We prepare for the temple by keeping the commandments and our baptismal covenant. A member who is ready has an interview with the bishop or branch president, and then with a member of the stake presidency or the mission president, and receives a temple recommend. We enter worthily because the temple is holy.',
    'In a psalm, David asked who shall stand in the Lord’s holy place. This was the answer.', 'What is one step I can take to prepare for the temple?'),
   ('Se préparer à entrer', 'Nous nous préparons au temple en respectant les commandements et notre alliance du baptême. Un membre qui est prêt a un entretien avec l’évêque ou le président de branche, puis avec un membre de la présidence de pieu ou le président de mission. Il reçoit une recommandation à l’usage du temple. Nous y entrons dignement, car le temple est saint.',
    'Dans un psaume, David a demandé qui se tiendra dans le lieu saint du Seigneur. Voici la réponse.', 'Quel pas puis-je faire pour me préparer au temple ?')),
 ]),
 dict(id='foundations', pic='rock', en=('Foundations of Christianity', 'The gospel Jesus Christ taught'), fr=('Les fondements du christianisme', 'L’Évangile que Jésus-Christ a enseigné'), days=[
  ('cosmos', ('Moses', 1, 39), 'What Is the Plan of Salvation?',
   ('God’s plan for us', 'We are spirit sons and daughters of our Heavenly Father. He prepared a plan so that we can come to earth, receive a body, learn and progress, and return to live with Him. This is the plan of salvation. Jesus Christ is at the center of it.',
    'Moses saw many worlds that God had created. He asked the Lord why He had made them, and the Lord told him about His work.', 'How does it change my day to know that I am part of God’s work?'),
   ('Le plan de Dieu pour nous', 'Nous sommes les fils et les filles d’esprit de notre Père céleste. Il a préparé un plan pour que nous venions sur la terre, recevions un corps, apprenions et progressions, puis retournions vivre avec lui. C’est le plan du salut. Jésus-Christ en est le centre.',
    'Moïse a vu de nombreux mondes que Dieu avait créés. Il a demandé au Seigneur pourquoi il les avait faits, et le Seigneur lui a parlé de son œuvre.', 'En quoi ma journée change-t-elle quand je sais que je fais partie de l’œuvre de Dieu ?')),
  ('boat', ('Hebrews', 11, 6), 'Must Faith Come Before Miracles? What Happens When Faith Is Absent?',
   ('Faith in Jesus Christ', 'Faith in the Lord Jesus Christ is the first principle of the gospel. It means to trust in Him, to rely on His Atonement and to follow His teachings. Faith is a principle of action and power. It leads us to obey.',
    'The Epistle to the Hebrews names men and women of old who lived by faith. It also teaches why faith matters.', 'What would I do today if I trusted Jesus Christ completely?'),
   ('La foi en Jésus-Christ', 'La foi au Seigneur Jésus-Christ est le premier principe de l’Évangile. C’est avoir confiance en lui, compter sur son expiation et suivre ses enseignements. La foi est un principe d’action et de pouvoir. Elle nous conduit à obéir.',
    'L’épître aux Hébreux nomme des hommes et des femmes d’autrefois qui ont vécu par la foi. Elle enseigne aussi pourquoi la foi est importante.', 'Que ferais-je aujourd’hui si j’avais une entière confiance en Jésus-Christ ?')),
  ('rainbow', ('Isaiah', 1, 18), 'What are the steps of true repentance?',
   ('Repentance', 'Repentance is a change of mind and heart. We recognize our sins, feel sorrow for them, confess them to God and to anyone we have hurt, forsake them and keep the commandments. Serious sins are also confessed to the bishop or branch president. We can be forgiven because of the Atonement of Jesus Christ.',
    'The people of Judah had turned away from the Lord. Through the prophet Isaiah, He invited them to come back.', 'What do I want to change with the Lord’s help?'),
   ('Le repentir', 'Le repentir est un changement d’état d’esprit et de cœur. Nous reconnaissons nos péchés, nous en éprouvons de la tristesse, nous les confessons à Dieu et à ceux que nous avons blessés, nous les délaissons et nous respectons les commandements. Les péchés graves se confessent aussi à l’évêque ou au président de branche. Nous pouvons être pardonnés grâce à l’expiation de Jésus-Christ.',
    'Le peuple de Juda s’était détourné du Seigneur. Par le prophète Ésaïe, il l’a invité à revenir.', 'Qu’est-ce que je veux changer avec l’aide du Seigneur ?')),
  ('stream', ('John', 3, 5), 'Why Is Baptism by Priesthood Authority Necessary?',
   ('Baptism', 'Baptism by immersion for the remission of sins is the first saving ordinance of the gospel. It must be performed by one who holds priesthood authority. When we are baptized, we covenant to take upon us the name of Jesus Christ, always remember Him and keep His commandments.',
    'Nicodemus came to Jesus Christ by night. He did not understand how a man could be born again. The Savior explained it to him.', 'What did I promise at my baptism, or what would I like to promise?'),
   ('Le baptême', 'Le baptême par immersion pour la rémission des péchés est la première ordonnance salvatrice de l’Évangile. Il doit être accompli par une personne qui détient l’autorité de la prêtrise. Quand nous sommes baptisés, nous faisons alliance de prendre sur nous le nom de Jésus-Christ, de toujours nous souvenir de lui et de respecter ses commandements.',
    'Nicodème est venu de nuit vers Jésus-Christ. Il ne comprenait pas comment un homme peut naître de nouveau. Le Sauveur le lui a expliqué.', 'Qu’ai-je promis à mon baptême, ou qu’aimerais-je promettre ?')),
  ('dove', ('Acts', 2, 38), 'How Is the Gift of the Holy Ghost Conferred?',
   ('The gift of the Holy Ghost', 'After baptism, a person is confirmed a member of the Church. The gift of the Holy Ghost is conferred by the laying on of hands by those who hold the Melchizedek Priesthood. It is the right to have His constant companionship when we are worthy. He guides, comforts and sanctifies us.',
    'On the day of Pentecost, many people were pricked in their heart by the preaching of the Apostle Peter. They asked what they should do.', 'What can I do to have the Holy Ghost with me today?'),
   ('Le don du Saint-Esprit', 'Après le baptême, la personne est confirmée membre de l’Église. Le don du Saint-Esprit est conféré par l’imposition des mains par des détenteurs de la Prêtrise de Melchisédek. C’est le droit d’avoir sa compagnie constante quand nous en sommes dignes. Il nous guide, nous console et nous sanctifie.',
    'Le jour de la Pentecôte, beaucoup de gens ont eu le cœur touché par la prédication de l’apôtre Pierre. Ils ont demandé ce qu’ils devaient faire.', 'Que puis-je faire pour avoir le Saint-Esprit avec moi aujourd’hui ?')),
  ('bread', ('Luke', 22, 19), 'Why is the sacrament taken every Sunday? Isn\'t that too frequent?',
   ('The sacrament', 'Each Sunday in sacrament meeting we partake of bread and water. The bread is in remembrance of the body of Jesus Christ, and the water is in remembrance of His blood. As we partake worthily, we renew our covenants, and we are promised that His Spirit will always be with us.',
    'At the Last Supper, the Savior gathered His Apostles. He introduced the sacrament to them.', 'What will I think about when I next partake of the sacrament?'),
   ('La Sainte-Cène', 'Chaque dimanche, à la réunion de Sainte-Cène, nous prenons du pain et de l’eau. Le pain est en souvenir du corps de Jésus-Christ, et l’eau est en souvenir de son sang. Quand nous les prenons dignement, nous renouvelons nos alliances, et il nous est promis d’avoir toujours son Esprit avec nous.',
    'Lors de la dernière Cène, le Sauveur a réuni ses apôtres. Il a institué la Sainte-Cène parmi eux.', 'À quoi vais-je penser la prochaine fois que je prendrai la Sainte-Cène ?')),
  ('compass', ('2 Nephi', 31, 20), 'How Do We Continue Following Christ After Baptism?',
   ('Endure to the end', 'To endure to the end is to stay on the covenant path all our life. We keep exercising faith in Jesus Christ, repenting, partaking of the sacrament, making and keeping temple covenants and serving others. The Savior helps us at every step.',
    'Nephi taught his people the doctrine of Christ. He told them what to do after baptism.', 'What will help me stay on the covenant path?'),
   ('Persévérer jusqu’à la fin', 'Persévérer jusqu’à la fin, c’est rester toute notre vie sur le chemin des alliances. Nous continuons à exercer la foi en Jésus-Christ, à nous repentir, à prendre la Sainte-Cène, à contracter et à respecter les alliances du temple et à servir les autres. Le Sauveur nous aide à chaque pas.',
    'Néphi a enseigné à son peuple la doctrine du Christ. Il lui a dit ce qu’il faut faire après le baptême.', 'Qu’est-ce qui m’aidera à rester sur le chemin des alliances ?')),
 ]),
]
# A question answered in a few days. day: title, picture, verse, what stands before it, what it teaches, its verses, what is not revealed.
# Sources: the scriptures and churchofjesuschrist.org only.
S = [
 dict(id='melchizedek', pic='star', section='priesthood_authority', en=('Who was Melchizedek?', 'He was a prophet, a great high priest of God and the king of Salem. He led his people to repent, and there was peace in the land. He was a type of Jesus Christ.'),
  fr=('Qui était Melchisédek ?', 'Il était prophète, grand prêtre éminent de Dieu et roi de Salem. Il a conduit son peuple au repentir, et la paix a régné dans le pays. Il était une figure de Jésus-Christ.'),
  source=('Guide to the Scriptures, “Melchizedek”', 'Guide des Écritures, « Melchisédek »', 'https://www.churchofjesuschrist.org/study/scriptures/gs/melchizedek?lang='),
  none=('The name of his father. Alma teaches only that Melchizedek reigned under him.', 'Le nom de son père. Alma enseigne seulement que Melchisédek a régné sous lui.'),
  clues=[
   ('He was a king and a priest. He blessed Abram, and Abram paid him tithes.', 'Il était roi et prêtre. Il a béni Abram, et Abram lui a payé la dîme.', 'Genesis 14:18–20', 'Genèse 14:18–20'),
   ('The Melchizedek Priesthood carries his name, because he was such a great high priest.', 'La Prêtrise de Melchisédek porte son nom, car il était un grand prêtre éminent.', 'Doctrine and Covenants 107:2–4', 'Doctrine et Alliances 107:2–4'),
   ('He preached repentance. His people repented, and he established peace in the land.', 'Il a prêché le repentir. Son peuple s’est repenti, et la paix a régné dans le pays.', 'Alma 13:17–18', 'Alma 13:17–18'),
   ('Jesus Christ is “a priest for ever after the order of Melchisedec.”', 'Jésus-Christ est « sacrificateur pour toujours selon l’ordre de Melchisédek ».', 'Hebrews 7:17', 'Hébreux 7:17')],
  days=[
   ('bread', ('Genesis', 14, 18),
    ('The king who met Abram', 'Abram had rescued his nephew Lot in battle. On his way home, this king came out to meet him.', 'Melchizedek was a prophet, a great high priest and the king of Salem. He blessed Abram, whose name was later changed to Abraham. Abram paid him tithes, one-tenth of all he possessed.', 'Genesis 14:19–20; Alma 13:14–15', 'Scripture does not say when or where Melchizedek was born.'),
    ('Le roi venu vers Abram', 'Abram avait délivré son neveu Lot au combat. Sur le chemin du retour, ce roi est venu à sa rencontre.', 'Melchisédek était prophète, grand prêtre éminent et roi de Salem. Il a béni Abram, qui a reçu plus tard le nom d’Abraham. Abram lui a payé la dîme, le dixième de tout ce qu’il possédait.', 'Genèse 14:19–20 ; Alma 13:14–15', 'Les Écritures ne disent pas quand ni où Melchisédek est né.')),
   ('lamp', ('D&C', 107, 2),
    ('His priesthood', 'The Lord gave this revelation on the priesthood through the Prophet Joseph Smith.', 'Before his day, it was called the Holy Priesthood, after the Order of the Son of God. The Church in ancient days used Melchizedek’s name so that the name of God would not be repeated too often. Melchizedek received the priesthood through the lineage of his fathers, and Abraham received it from him.', 'Doctrine and Covenants 107:3–4; Doctrine and Covenants 84:14', 'Scripture does not name the person who ordained him.'),
    ('Sa prêtrise', 'Le Seigneur a donné cette révélation sur la prêtrise par l’intermédiaire de Joseph Smith, le prophète.', 'Avant son temps, elle s’appelait la Sainte Prêtrise selon l’ordre du Fils de Dieu. L’Église, dans les temps anciens, lui a donné le nom de Melchisédek pour ne pas répéter trop souvent le nom de Dieu. Melchisédek a reçu la prêtrise par le lignage de ses pères, et Abraham l’a reçue de lui.', 'Doctrine et Alliances 107:3–4 ; Doctrine et Alliances 84:14', 'Les Écritures ne nomment pas la personne qui l’a ordonné.')),
   ('hills', ('Alma', 13, 18),
    ('The people who repented', 'Alma called the people of Ammonihah to repentance. He told them about Melchizedek and his people.', 'The people of Salem had fallen into great wickedness. Melchizedek had mighty faith, held the high priesthood and preached repentance. They repented, and there was peace.', 'Alma 13:17–19', 'Scripture does not say how long he reigned, and it does not name his father.'),
    ('Le peuple qui s’est repenti', 'Alma appelait le peuple d’Ammonihah au repentir. Il lui a parlé de Melchisédek et de son peuple.', 'Le peuple de Salem était tombé dans une grande méchanceté. Melchisédek avait une grande foi, détenait la haute prêtrise et a prêché le repentir. Le peuple s’est repenti, et il y a eu la paix.', 'Alma 13:17–19', 'Les Écritures ne disent pas combien de temps il a régné et ne nomment pas son père.')),
   ('sunrise', ('Hebrews', 7, 17),
    ('A type of Jesus Christ', 'The Epistle to the Hebrews teaches that Jesus Christ fulfilled this old prophecy.', 'Melchizedek was a type of Jesus Christ, our King, our great High Priest and the Prince of Peace. Hebrews 7:3 says “without father, without mother”. The Joseph Smith Translation shows that these words speak of the priesthood, not of the man.', 'Alma 13:18; Isaiah 9:6; Joseph Smith Translation, Hebrews 7:3', 'Scripture does not say how his life on earth ended.'),
    ('Une figure de Jésus-Christ', 'L’épître aux Hébreux enseigne que Jésus-Christ a accompli cette ancienne prophétie.', 'Melchisédek était une figure de Jésus-Christ, notre Roi, notre souverain sacrificateur et le Prince de la paix. Hébreux 7:3 dit « sans père, sans mère ». La traduction de Joseph Smith montre que ces mots parlent de la prêtrise, et non de l’homme.', 'Alma 13:18 ; Ésaïe 9:6 ; Traduction de Joseph Smith, Hébreux 7:3', 'Les Écritures ne disent pas comment sa vie sur la terre s’est terminée.')),
  ]),
]
# What it means for me: it takes the lesson of each day into the reader's own life, with one more verse to open.
# (words, verses), first English, then French. The last one is for the page with the answer. Since number 8 the app
# shows this in the place of what is not revealed, which stays above only for older versions of the app.
ME = {
 'melchizedek': [
  (('Abram paid tithes to God’s priest. When I pay my tithing, I show my faith in God.', 'Malachi 3:10'),
   ('Abram a payé la dîme au sacrificateur de Dieu. Quand je paie la dîme, je montre ma foi en Dieu.', 'Malachie 3:10')),
  (('The same priesthood is on the earth today. In its ordinances I can feel the power of God in my life.', 'Doctrine and Covenants 84:19–20'),
   ('La même prêtrise est sur la terre aujourd’hui. Dans ses ordonnances, je peux ressentir le pouvoir de Dieu dans ma vie.', 'Doctrine et Alliances 84:19–20')),
  (('When I repent through Jesus Christ, I can feel peace too.', 'Mosiah 4:3'),
   ('Quand je me repens grâce à Jésus-Christ, je peux ressentir la paix, moi aussi.', 'Mosiah 4:3')),
  (('Jesus Christ is my great High Priest. I can pray to God in His name for mercy and help.', 'Hebrews 4:14–16'),
   ('Jésus-Christ est mon souverain sacrificateur. Je peux prier Dieu en son nom pour obtenir miséricorde et secours.', 'Hébreux 4:14–16')),
  (('Through the faith of one man, a whole people repented. My faith can help someone come unto Jesus Christ.', 'Doctrine and Covenants 18:15–16'),
   ('Par la foi d’un seul homme, tout un peuple s’est repenti. Ma foi peut aider quelqu’un à venir à Jésus-Christ.', 'Doctrine et Alliances 18:15–16'))],
}
# The one main point of each day (English, French). It stands on the last page, and at the top of the next day.
POINTS = {
 'jesus_christ': [
  ('Jesus Christ was with the Father before the world was.', 'Jésus-Christ était avec le Père avant que le monde fût.'),
  ('He was born in Bethlehem, the Only Begotten Son of God.', 'Il est né à Bethléhem, le Fils unique de Dieu.'),
  ('He was baptized to fulfill all righteousness.', 'Il a été baptisé pour accomplir toute justice.'),
  ('He taught us to love one another.', 'Il nous a enseigné à nous aimer les uns les autres.'),
  ('He took upon Himself the sins of the world.', 'Il a pris sur lui les péchés du monde.'),
  ('He overcame death, so all will be resurrected.', 'Il a vaincu la mort, et tous ressusciteront.'),
  ('He lives, and He will come again.', 'Il vit, et il reviendra.')],
 'godhead': [
  ('The Father, the Son and the Holy Ghost are three separate beings.', 'Le Père, le Fils et le Saint-Esprit sont trois êtres distincts.'),
  ('God is the Father of our spirits, and He knows each of us.', 'Dieu est le Père de notre esprit, et il connaît chacun de nous.'),
  ('Jesus Christ is the Only Begotten Son of God in the flesh.', 'Jésus-Christ est le Fils unique de Dieu dans la chair.'),
  ('The Holy Ghost bears witness of the Father and the Son.', 'Le Saint-Esprit rend témoignage du Père et du Fils.'),
  ('We were created in the image of God.', 'Nous avons été créés à l’image de Dieu.'),
  ('They are one in purpose, in love and in doctrine.', 'Ils sont un dans leur but, dans leur amour et dans leur doctrine.'),
  ('We pray to our Heavenly Father in the name of Jesus Christ.', 'Nous prions notre Père céleste au nom de Jésus-Christ.')],
 'restoration': [
  ('Jesus Christ established His Church and called Apostles.', 'Jésus-Christ a établi son Église et appelé des apôtres.'),
  ('After the Apostles died, priesthood authority was taken from the earth.', 'Après la mort des apôtres, l’autorité de la prêtrise a été retirée de la terre.'),
  ('Joseph Smith searched the scriptures for an answer.', 'Joseph Smith a sondé les Écritures pour trouver une réponse.'),
  ('God the Father and Jesus Christ appeared to him.', 'Dieu le Père et Jésus-Christ lui sont apparus.'),
  ('He translated the Book of Mormon by the gift and power of God.', 'Il a traduit le Livre de Mormon par le don et le pouvoir de Dieu.'),
  ('Heavenly messengers conferred the priesthood upon Joseph and Oliver.', 'Des messagers célestes ont conféré la prêtrise à Joseph et à Oliver.'),
  ('Jesus Christ leads His Church today through a living prophet.', 'Jésus-Christ dirige son Église aujourd’hui par un prophète vivant.')],
 'book_of_mormon': [
  ('The Book of Mormon is another testament of Jesus Christ.', 'Le Livre de Mormon est un autre témoignage de Jésus-Christ.'),
  ('The Lord led Lehi’s family to a promised land.', 'Le Seigneur a conduit la famille de Léhi vers une terre de promission.'),
  ('King Benjamin taught the Atonement of Jesus Christ.', 'Le roi Benjamin a enseigné l’expiation de Jésus-Christ.'),
  ('Faith grows when we nourish the word of God.', 'La foi grandit quand nous nourrissons la parole de Dieu.'),
  ('The risen Savior visited and taught the Nephites.', 'Le Sauveur ressuscité a visité et instruit les Néphites.'),
  ('Moroni hid up the plates for the latter days.', 'Moroni a caché les plaques pour les derniers jours.'),
  ('We can ask God, and know that it is true.', 'Nous pouvons interroger Dieu et savoir qu’il est vrai.')],
 'temple': [
  ('The temple is the house of the Lord.', 'Le temple est la maison du Seigneur.'),
  ('The Lord’s people built temples in ancient times.', 'Le peuple du Seigneur construisait des temples autrefois.'),
  ('The Savior appeared in the Kirtland Temple.', 'Le Sauveur est apparu dans le temple de Kirtland.'),
  ('In the endowment, we make sacred covenants with God.', 'Dans la dotation, nous faisons des alliances sacrées avec Dieu.'),
  ('Families can be sealed for time and all eternity.', 'Les familles peuvent être scellées pour le temps et pour toute l’éternité.'),
  ('We receive ordinances in behalf of our ancestors.', 'Nous recevons des ordonnances en faveur de nos ancêtres.'),
  ('We prepare to enter the temple worthily.', 'Nous nous préparons à entrer dignement au temple.')],
 'foundations': [
  ('God prepared a plan so that we can return to Him.', 'Dieu a préparé un plan pour que nous retournions à lui.'),
  ('Faith in the Lord Jesus Christ is the first principle of the gospel.', 'La foi au Seigneur Jésus-Christ est le premier principe de l’Évangile.'),
  ('We can be forgiven because of the Atonement of Jesus Christ.', 'Nous pouvons être pardonnés grâce à l’expiation de Jésus-Christ.'),
  ('Baptism is the first saving ordinance of the gospel.', 'Le baptême est la première ordonnance salvatrice de l’Évangile.'),
  ('The gift of the Holy Ghost is conferred by the laying on of hands.', 'Le don du Saint-Esprit est conféré par l’imposition des mains.'),
  ('In the sacrament, we renew our covenants.', 'Dans la Sainte-Cène, nous renouvelons nos alliances.'),
  ('We stay on the covenant path all our life.', 'Nous restons toute notre vie sur le chemin des alliances.')],
}
if easter.phase():
    J.insert(0 if easter.phase() == 1 else len(J), easter.J); POINTS['easter'] = easter.POINTS
def verse(b, c, v):
    return dict(ref=f'{ENB.get(b, b)} {c}:{v}', refFr=f'{FRB[b]} {c}:{v}', key=f'{b} {c}:{v}', text=EN[b][str(c)][str(v)].strip(), textFr=FR[b][str(c)][str(v)].strip())
def day(d):
    pic, r, full, en, fr = d; k = ('title', 'lesson', 'lead', 'ask')
    return dict(pic=pic, full=full, verse=verse(*r), en=dict(zip(k, en)), fr=dict(zip(k, fr)))
out = dict(v=V, journeys=[dict(id=j['id'], pic=j['pic'], en=dict(title=j['en'][0], line=j['en'][1]), fr=dict(title=j['fr'][0], line=j['fr'][1]), days=[day(d) for d in j['days']]) for j in J])
for j in out['journeys']:
    assert len(POINTS[j['id']]) == len(j['days'])
    for d, (e, f) in zip(j['days'], POINTS[j['id']]): d['en']['point'] = e; d['fr']['point'] = f
# The two later slides of every day, and one small thing to do today (deeper.py). Older versions of the app skip them.
from deeper import MORE, ALSO
if easter.phase(): MORE['easter'] = easter.MORE; ALSO['easter'] = easter.ALSO
assert set(MORE) == {j['id'] for j in out['journeys']}
for j in out['journeys']:
    assert len(MORE[j['id']]) == len(j['days'])
    for d, (w, _, e, f) in zip(j['days'], MORE[j['id']]):
        assert len(e) == len(f) == 3 and all(e) and all(f)
        d['also'] = []
        for b, c, a, z in ALSO.get(j['id'], {}).get(j['days'].index(d) + 1, []):
            assert all(EN[b][str(c)][str(v)] and FR[b][str(c)][str(v)] for v in range(a, z + 1))
            d['also'].append(f'{ENB.get(b, b)} {c}:{a}' + (f'–{z}' if z > a else ''))
        d['witness'] = verse(*w); assert d['witness']['key'] != d['verse']['key']
        d['en'].update(zip(('means', 'witness', 'today'), e)); d['fr'].update(zip(('means', 'witness', 'today'), f))
def sday(d):
    pic, r, en, fr = d; k = ('title', 'lead', 'lesson', 'proof', 'ask')
    return dict(pic=pic, full='', verse=verse(*r), en=dict(zip(k, en)), fr=dict(zip(k, fr)))
out['searches'] = [dict(id=s['id'], pic=s['pic'], section=s['section'], url=s['source'][2],
    en=dict(title=s['en'][0], answer=s['en'][1], source=s['source'][0], none=s['none'][0], clues=[[c[0], c[2]] for c in s['clues']]),
    fr=dict(title=s['fr'][0], answer=s['fr'][1], source=s['source'][1], none=s['none'][1], clues=[[c[1], c[3]] for c in s['clues']]),
    days=[sday(d) for d in s['days']]) for s in S]
assert set(ME) == {s['id'] for s in S}
for s in out['searches']:
    assert len(ME[s['id']]) == len(s['days']) + 1
    for o, (e, f) in zip(s['days'] + [s], ME[s['id']]):
        o['en']['me'], o['en']['meProof'] = e; o['fr']['me'], o['fr']['meProof'] = f
# The pictures of the journeys are their own: hymns/j_<name>_<day>.webp, and day 0 is the cover. Never shared with
# the lessons or the hymns. To change one, add it under a new name: a phone does not fetch the same name twice.
NAME = dict(jesus_christ='jesus', book_of_mormon='mormon')
for j in out['journeys'] + out['searches']:
    j['pic'] = 'j_%s_0' % NAME.get(j['id'], j['id'])
    for n, d in enumerate(j['days'], 1): d['pic'] = 'j_%s_%d' % (NAME.get(j['id'], j['id']), n)
for j in out['journeys'] + out['searches']:
    for name in [j['pic']] + [d['pic'] for d in j['days']]:
        assert os.path.exists(os.path.join(H, '..', '..', 'hymns', name + '.webp')), name
        # The copy for screens of 720 pixels: tools/pictures/make_small.py makes it.
        assert os.path.exists(os.path.join(H, '..', '..', 'hymns', 'm', name + '.webp')), name
json.dump(out, open(os.path.join(H, '..', '..', 'journeys', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    for j in out['journeys'] + out['searches']:
        assert len(j['days']) in (4, 7, 8)
        for d in j['days']: print(d['verse']['ref'], '|', d['verse']['text'], '\n   ', d['verse']['refFr'], '|', d['verse']['textFr'])
