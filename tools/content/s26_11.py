# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2026 · Paper 11'; CODE = '0520/11/M/J/26'
CH_LABELS = {'c9': 'Q9–14 Magazine', 'c15': 'Q15–19 Anciens élèves', 'c20': 'Q20–24 Antoine', 'c25': 'Q25–28 Antoine', 'c29': 'Q29–34 Iris', 'c35': 'Q35–37 Alex'}
Q = []
# ---- Part 1: pictures
Q.append(P(1, 'La chambre 8 est en face de quelle pièce ?', 'Room 8 is opposite which room?',
  {'A': ('le salon', 'living room'), 'B': ('la cuisine', 'kitchen'), 'C': ('la salle de bains', 'bathroom'), 'D': ('la salle à manger', 'dining room')},
  'en face de la salle à manger', heard={'D': [('en face de la salle à manger', 'opposite the dining room')]}))
Q.append(P(2, 'Le petit déjeuner est servi à partir de quelle heure ?', 'From what time is breakfast served?',
  {'A': ('sept heures', '7:00'), 'B': ('sept heures et quart', '7:15'), 'C': ('sept heures et demie', '7:30'), 'D': ('huit heures moins le quart', '7:45')},
  'à partir de sept heures et demie', dx=[('A', 'You will hear the hour “sept heures”. Listen to what is added after it.', 'Vous entendrez l’heure « sept heures ». Écoutez ce qui est ajouté après.', 'sept heures')],
  heard={'C': [('sept heures et demie', 'half past seven')], 'A': [('sept heures', 'seven o’clock')]}))
Q.append(P(3, 'Qu’est-ce qu’il y a dans le placard ?', 'What is in the cupboard?',
  {'A': ('l’oreiller', 'pillow'), 'B': ('le fer à repasser', 'iron'), 'C': ('la couverture', 'blanket'), 'D': ('le sèche-cheveux', 'hairdryer')},
  'une couverture dans le placard', heard={'C': [('une couverture', 'a blanket')]}))
Q.append(P(4, 'L’école de ski est après quel bâtiment ?', 'The ski school is after which building?',
  {'A': ('l’office de tourisme', 'tourist office'), 'B': ('la poste', 'post office'), 'C': ('la mairie', 'town hall'), 'D': ('la banque', 'bank')},
  'juste après l’office de tourisme', heard={'A': [('l’office de tourisme', 'the tourist office')]}))
Q.append(P(5, 'Qu’est-ce que l’employée vous propose ?', 'What does the shop assistant offer you?',
  {'A': ('le sac à dos', 'backpack'), 'B': ('les gants', 'gloves'), 'C': ('les lunettes', 'goggles / sunglasses'), 'D': ('le bonnet', 'woolly hat')},
  'besoin de lunettes de soleil aussi', heard={'C': [('lunettes de soleil', 'sunglasses')]}))
Q.append(P(6, 'Qu’est-ce que vous pouvez goûter ?', 'What can you taste?',
  {'A': ('la confiture', 'jam'), 'B': ('le miel', 'honey'), 'C': ('les biscuits', 'biscuits'), 'D': ('le fromage', 'cheese')},
  'goûter aux fromages de la région', heard={'D': [('fromages de la région', 'cheeses of the region')]}))
Q.append(P(7, 'Qu’est-ce que Carla va faire ce soir ?', 'What is Carla going to do this evening?',
  {'A': ('aller au restaurant', 'go to a restaurant'), 'B': ('aller au cinéma', 'go to the cinema'), 'C': ('jouer au bowling', 'go bowling'), 'D': ('aller en boîte / danser', 'go clubbing / dance')},
  'Je vais au cinéma ce soir', heard={'B': [('Je vais au cinéma ce soir', 'I am going to the cinema tonight')]}))
Q.append(P(8, 'Quel temps fait-il aujourd’hui ?', 'What is the weather like today?',
  {'A': ('le brouillard', 'fog'), 'B': ('le vent', 'wind'), 'C': ('la pluie', 'rain'), 'D': ('l’orage', 'thunderstorm')},
  'il y a du brouillard', heard={'A': [('il y a du brouillard', 'there is fog')]}))
# ---- Part 2: magazine announcement
Q.append(P(9, 'Nouveau magazine disponible le … juin.', 'New magazine available on … June.',
  {'A': ('13', 'the 13th'), 'B': ('14', 'the 14th'), 'C': ('15', 'the 15th'), 'D': ('16', 'the 16th')},
  'samedi 16 juin', heard={'D': [('samedi 16 juin', 'Saturday 16 June')]}))
Q.append(P(10, 'Préparez un plat végétarien avec :', 'Prepare a vegetarian dish with:',
  {'A': ('les champignons', 'mushrooms'), 'B': ('les poivrons', 'peppers'), 'C': ('le chou-fleur', 'cauliflower'), 'D': ('les carottes', 'carrots')},
  'avec des champignons', heard={'A': [('avec des champignons', 'with mushrooms')]}))
Q.append(P(11, 'Idées pour fêter :', 'Ideas for celebrating:',
  {'A': ('Noël', 'Christmas'), 'B': ('un diplôme', 'graduation'), 'C': ('un anniversaire', 'a birthday'), 'D': ('un mariage', 'a wedding')},
  'idées originales pour fêter un anniversaire', heard={'C': [('fêter un anniversaire', 'to celebrate a birthday')]}))
Q.append(P(12, 'Ce mois-ci, dans notre magazine, article sur :', 'This month in our magazine, an article about:',
  {'A': ('les cerises', 'cherries'), 'B': ('la fraise', 'strawberry'), 'C': ('la pêche', 'peach'), 'D': ('la pastèque', 'watermelon')},
  'tout un article sur la fraise', heard={'B': [('un article sur la fraise', 'an article about the strawberry')]}))
Q.append(P(13, 'Stéphanie est :', 'Stéphanie is:',
  {'A': ('boulangère / commerçante', 'baker / shop assistant'), 'B': ('bouchère', 'butcher'), 'C': ('pêcheuse', 'fisherwoman'), 'D': ('jardinière', 'gardener')},
  'Stéphanie, une jeune jardinière', heard={'D': [('une jeune jardinière', 'a young gardener')]}))
Q.append(P(14, 'Le gagnant de la compétition recevra :', 'The winner of the competition will receive:',
  {'A': ('un barbecue', 'barbecue'), 'B': ('un livre de cuisine', 'cookbook'), 'C': ('une machine à café', 'coffee machine'), 'D': ('une casserole', 'saucepan')},
  'Le gagnant recevra une machine à café', heard={'C': [('une machine à café', 'a coffee machine')]}))
# ---- Part 3: Q15-19 matching
LETTER = dict(opts={'A': ('habite à l’étranger.', 'lives abroad.'), 'B': ('écrit des romans.', 'writes novels.'), 'C': ('voyage beaucoup pour son travail.', 'travels a lot for work.'),
                    'D': ('était très sympathique.', 'was very nice.'), 'E': ('a un enfant.', 'has a child.'), 'F': ('espérait devenir riche.', 'hoped to become rich.')},
  who={'A': 'Mylène', 'C': 'Dominique', 'D': 'Charlie', 'E': 'Frédéric', 'F': 'Yasmina'},
  heard={'A': [('elle vivait en Australie maintenant', 'she lived in Australia now')], 'C': [('Il visite plein de pays différents', 'he visits lots of different countries')],
         'D': [('Il était vraiment gentil', 'he was really kind')], 'E': [('Ils ont eu une petite fille l’an dernier', 'they had a little girl last year')],
         'F': [('gagner beaucoup d’argent', 'to earn a lot of money')]})
Q.append(LET(15, LETTER['who'], 'Ils ont eu une petite fille l’an dernier'))
Q.append(LET(16, LETTER['who'], 'il est steward pour une grande compagnie aérienne'))
Q.append(LET(17, LETTER['who'], 'elle vivait en Australie maintenant'))
Q.append(LET(18, LETTER['who'], 'elle voulait être célèbre et gagner beaucoup d’argent'))
Q.append(LET(19, LETTER['who'], 'Il était vraiment gentil'))
# ---- Part 4: interview with Antoine
Q.append(T(20, 'Antoine a découvert l’aviron…', 'Antoine discovered rowing…',
  {'A': ('à la télévision.', 'on television.'), 'B': ('à l’âge de 12 ans.', 'at the age of 12.'), 'C': ('en vacances avec ses parents.', 'on holiday with his parents.')},
  'J’avais tout juste 12 ans',
  x={'C': ('heard', 'He was on holiday, but at a holiday camp (“colonie de vacances”), not with his parents.', 'Il était en vacances, mais en colonie de vacances, pas avec ses parents.', 'J’étais en colonie de vacances')},
  dx=[('C', 'You will hear about holidays (“colonie de vacances”). Listen to WHO he was with.', 'Vous entendrez parler de vacances (« colonie de vacances »). Écoutez AVEC QUI il était.', 'J’étais en colonie de vacances')],
  heard={'B': [('J’avais tout juste 12 ans', 'I was just 12 years old')], 'C': [('J’étais en colonie de vacances', 'I was at a holiday camp')]}))
Q.append(T(21, 'Antoine a décidé de pratiquer l’aviron pour être…', 'Antoine decided to take up rowing to be…',
  {'A': ('moins maigre.', 'less skinny.'), 'B': ('avec son meilleur ami.', 'with his best friend.'), 'C': ('comme son grand frère.', 'like his big brother.')},
  'J’étais un garçon plutôt maigre',
  x={'C': ('opp', 'He did NOT want to go to a gym like his brother.', 'Il ne voulait PAS aller à une salle de gym comme son frère.', 'Je ne voulais pas aller à une salle de gym comme mon frère')},
  dx=[('C', 'You will hear about his brother. Listen to whether Antoine wanted to do what his brother does.', 'Vous entendrez parler de son frère. Écoutez si Antoine voulait faire comme lui.', 'comme mon frère')],
  heard={'A': [('J’étais un garçon plutôt maigre', 'I was a rather skinny boy')], 'C': [('comme mon frère', 'like my brother')]}))
Q.append(T(22, 'Antoine trouve parfois difficile d’aller à l’entraînement car il…', 'Antoine sometimes finds it hard to go to training because he…',
  {'A': ('prépare un examen.', 'is preparing for an exam.'), 'B': ('travaille tard le soir.', 'works late in the evening.'), 'C': ('habite loin du club.', 'lives far from the club.')},
  'le club est loin de chez moi',
  x={'B': ('heard', 'It is his PARENTS who work (“s’ils travaillent”), not Antoine.', 'Ce sont ses PARENTS qui travaillent (« s’ils travaillent »), pas Antoine.', 'Mes parents ne peuvent pas m’emmener s’ils travaillent')},
  dx=[('B', 'You will hear the word “travaillent”. Check WHO is working.', 'Vous entendrez le mot « travaillent ». Vérifiez QUI travaille.', 'Mes parents ne peuvent pas m’emmener s’ils travaillent')],
  heard={'C': [('le club est loin de chez moi', 'the club is far from my home')], 'B': [('s’ils travaillent', 'if they are working')]}))
Q.append(T(23, 'Antoine aime l’aviron car il…', 'Antoine likes rowing because he…',
  {'A': ('rencontre des athlètes célèbres.', 'meets famous athletes.'), 'B': ('peut pratiquer ce sport toute l’année.', 'can do this sport all year round.'), 'C': ('se sent calme sur l’eau.', 'feels calm on the water.')},
  'sur l’eau, je ressens un sentiment de tranquillité', heard={'C': [('un sentiment de tranquillité et de bien-être', 'a feeling of peace and well-being')]}))
Q.append(T(24, 'Le samedi au club, Antoine…', 'On Saturdays at the club, Antoine…',
  {'A': ('fait du bricolage.', 'does DIY.'), 'B': ('prend part à des compétitions.', 'takes part in competitions.'), 'C': ('range le matériel dans le garage.', 'tidies the equipment in the garage.')},
  'On discute en bricolant',
  x={'C': ('heard', 'The garage is mentioned, but they REPAIR and repaint the boats there; nobody tidies the equipment.', 'Le garage est mentionné, mais on y RÉPARE et repeint les bateaux ; personne n’y range le matériel.', 'On répare les bateaux dans le garage')},
  dx=[('C', 'You will hear about the garage. Listen to what they do there.', 'Vous entendrez parler du garage. Écoutez ce qu’on y fait.', 'On répare les bateaux dans le garage')],
  heard={'A': [('On discute en bricolant', 'we chat while doing DIY')], 'C': [('On répare les bateaux dans le garage', 'we repair the boats in the garage')]}))
Q.append(T(25, 'Selon Antoine, qu’est-ce qu’il faut surtout pour réussir dans ce sport ?', 'According to Antoine, what is most needed to succeed in this sport?',
  {'A': ('une alimentation saine', 'a healthy diet'), 'B': ('une bonne entente dans l’équipe', 'a good understanding in the team'), 'C': ('une excellente forme physique', 'excellent physical fitness')},
  'de bien s’entendre avec ses équipiers',
  x={'C': ('opp', 'Physical qualities are mentioned, but teamwork counts MORE.', 'Les qualités physiques sont mentionnées, mais l’entente compte PLUS.', 'Ça compte plus que les qualités physiques')},
  dx=[('C', 'You will hear “qualités physiques”. Check whether they come first or second.', 'Vous entendrez « qualités physiques ». Vérifiez si elles passent en premier ou en second.', 'Ça compte plus que les qualités physiques')],
  heard={'B': [('bien s’entendre avec ses équipiers', 'to get on well with your teammates')], 'C': [('les qualités physiques', 'physical qualities')]}))
Q.append(T(26, 'François, l’entraîneur, …', 'François, the coach, …',
  {'A': ('est célibataire.', 'is single.'), 'B': ('a mauvais caractère.', 'is bad-tempered.'), 'C': ('vient d’arriver au club.', 'has just joined the club.')},
  'Il est arrivé au club récemment',
  x={'B': ('opp', 'He is “très positif”, the opposite of bad-tempered.', 'Il est « très positif », le contraire d’avoir mauvais caractère.', 'François est très positif')},
  dx=[('B', 'You will hear how François is described. Is it good or bad?', 'Vous entendrez comment François est décrit. Est-ce positif ou négatif ?', 'François est très positif')],
  heard={'C': [('Il est arrivé au club récemment', 'he arrived at the club recently')], 'B': [('François est très positif', 'François is very positive')]}))
Q.append(T(27, 'Cette année, le club a…', 'This year, the club has…',
  {'A': ('perdu son sponsor.', 'lost its sponsor.'), 'B': ('dû louer un autre bâtiment.', 'had to rent another building.'), 'C': ('pu acheter de nouveaux bateaux.', 'been able to buy new boats.')},
  'on a pu faire l’achat de plusieurs bateaux neufs',
  x={'A': ('opp', 'The sponsor gave the club a lot of money; it did not leave.', 'Le sponsor a donné beaucoup d’argent au club ; il n’est pas parti.', 'le club a reçu beaucoup d’argent de notre sponsor')},
  dx=[('A', 'You will hear the word “sponsor”. Listen to what the sponsor did.', 'Vous entendrez le mot « sponsor ». Écoutez ce que le sponsor a fait.', 'le club a reçu beaucoup d’argent de notre sponsor')],
  heard={'C': [('l’achat de plusieurs bateaux neufs', 'buying several new boats')], 'A': [('beaucoup d’argent de notre sponsor', 'a lot of money from our sponsor')]}))
Q.append(T(28, 'L’ambition d’Antoine, c’est de…', 'Antoine’s ambition is to…',
  {'A': ('faire de l’aviron dans un autre pays.', 'row in another country.'), 'B': ('gagner de nombreuses médailles.', 'win many medals.'), 'C': ('participer aux championnats de France.', 'take part in the French championships.')},
  'd’aller au Canada pour faire de l’aviron',
  x={'C': ('opp', 'The championships he mentions are the WORLD championships, and for club members.', 'Les championnats mentionnés sont les championnats du MONDE, et pour les membres du club.', 'aux championnats du monde')},
  dx=[('C', 'You will hear about championships. Check which ones, and for whom.', 'Vous entendrez parler de championnats. Vérifiez lesquels, et pour qui.', 'aux championnats du monde')],
  heard={'A': [('d’aller au Canada pour faire de l’aviron', 'to go to Canada to row')], 'C': [('aux championnats du monde', 'to the world championships')]}))
# ---- Part 5: interview with Iris
Q.append(T(29, 'À Nantes, l’Heure Partagée…', 'In Nantes, “l’Heure Partagée”…',
  {'A': ('a été créée en mai 2023.', 'was created in May 2023.'), 'B': ('comprend une centaine de bénévoles.', 'has about a hundred volunteers.'), 'C': ('vient en aide à des écoliers.', 'helps schoolchildren.'), 'D': ('est financée par les commerçants.', 'is funded by shopkeepers.')},
  'des enfants à faire leurs devoirs',
  x={'A': ('opp', 'Nantes has taken part since MARCH 2023, not May.', 'Nantes participe depuis MARS 2023, pas mai.', 'depuis mars 2023'), 'B': ('opp', 'It is more than a hundred TOWNS that take part, not volunteers.', 'Ce sont plus d’une centaine de VILLES qui participent, pas de bénévoles.', 'Plus d’une centaine de villes participent')},
  dx=[('A', 'You will hear a month and a year. Check the month carefully.', 'Vous entendrez un mois et une année. Vérifiez bien le mois.', 'depuis mars 2023'), ('B', 'You will hear “une centaine”. Check WHAT there are a hundred of.', 'Vous entendrez « une centaine ». Vérifiez une centaine de QUOI.', 'Plus d’une centaine de villes participent')],
  heard={'C': [('des enfants à faire leurs devoirs', 'children with their homework')], 'A': [('depuis mars 2023', 'since March 2023')], 'B': [('Plus d’une centaine de villes', 'more than a hundred towns')]}))
Q.append(T(30, 'Pour être bénévole pour l’Heure Partagée, il faut…', 'To be a volunteer for “l’Heure Partagée”, you have to…',
  {'A': ('envoyer son CV à la mairie.', 'send your CV to the town hall.'), 'B': ('passer un entretien téléphonique.', 'have a telephone interview.'), 'C': ('faire une vidéo pour se présenter.', 'make a video to introduce yourself.'), 'D': ('être âgé de plus de 18 ans.', 'be over 18.')},
  'un entretien au téléphone',
  x={'A': ('heard', 'The town hall is mentioned, but you register with a form on its website, not by sending a CV.', 'La mairie est mentionnée, mais on s’inscrit avec un formulaire sur son site, pas avec un CV.', 'vous devez vous inscrire sur le site de la mairie en remplissant un formulaire')},
  dx=[('A', 'You will hear about the town hall (“mairie”). Listen to what you do there.', 'Vous entendrez parler de la mairie. Écoutez ce qu’on y fait.', 'vous devez vous inscrire sur le site de la mairie en remplissant un formulaire')],
  heard={'B': [('un entretien au téléphone', 'a phone interview')], 'A': [('le site de la mairie en remplissant un formulaire', 'the town hall website by filling in a form')]}))
Q.append(T(31, 'Récemment, de jeunes lycéens ont…', 'Recently, some young pupils have…',
  {'A': ('planté des arbres.', 'planted trees.'), 'B': ('chanté au théâtre de la ville.', 'sung at the town theatre.'), 'C': ('animé un atelier d’informatique.', 'run a computing workshop.'), 'D': ('rendu visite à des retraités.', 'visited retired people.')},
  'plusieurs activités dans une maison de retraite',
  x={'B': ('heard', 'They sang, but with the residents of the care home, not at a theatre.', 'Ils ont chanté, mais avec les résidents de la maison de retraite, pas dans un théâtre.', 'chanté avec les résidents'), 'C': ('heard', 'They ran a workshop, but a beauty and hairdressing one, not computing.', 'Ils ont animé un atelier, mais de beauté et de coiffure, pas d’informatique.', 'un atelier de beauté et de coiffure')},
  dx=[('B', 'You will hear “chanté”. Listen to WHERE and with whom.', 'Vous entendrez « chanté ». Écoutez OÙ et avec qui.', 'chanté avec les résidents'), ('C', 'You will hear about a workshop (“atelier”). Listen to what kind.', 'Vous entendrez parler d’un atelier. Écoutez de quel genre.', 'un atelier de beauté et de coiffure')],
  heard={'D': [('dans une maison de retraite', 'in a care home for the elderly')], 'B': [('chanté avec les résidents', 'sang with the residents')], 'C': [('un atelier de beauté et de coiffure', 'a beauty and hairdressing workshop')]}))
Q.append(T(32, 'Qu’est-ce qu’Iris apprécie le plus dans son action bénévole ?', 'What does Iris appreciate most about her volunteering?',
  {'A': ('les valeurs de l’organisation', 'the values of the organisation'), 'B': ('donner du bonheur aux gens', 'bringing happiness to people'), 'C': ('sortir avec les autres bénévoles', 'going out with the other volunteers'), 'D': ('les bonnes relations avec certains voisins', 'good relationships with some neighbours')},
  'Ce qui compte surtout pour moi finalement, c’est que ça me permet de former des relations fortes',
  x={'A': ('heard', 'Values are mentioned as important, but what matters MOST to her is something else.', 'Les valeurs sont mentionnées, mais ce qui compte LE PLUS pour elle est autre chose.', 'Les valeurs d’entraide et de solidarité sont si importantes'), 'B': ('heard', 'Bringing happiness is mentioned, but she says what counts “surtout” is something else.', 'Apporter du bonheur est mentionné, mais ce qui compte « surtout », c’est autre chose.', 'apporter un peu de bonheur autour de moi')},
  dx=[('A', 'You will hear about values. Is it what she appreciates MOST?', 'Vous entendrez parler de valeurs. Est-ce ce qu’elle apprécie LE PLUS ?', 'Les valeurs d’entraide et de solidarité sont si importantes'), ('B', 'You will hear about bringing happiness. Is it what she appreciates MOST?', 'Vous entendrez parler de bonheur. Est-ce ce qu’elle apprécie LE PLUS ?', 'apporter un peu de bonheur autour de moi')],
  heard={'D': [('des relations fortes avec des personnes qui habitent près de chez moi', 'strong relationships with people who live near me')], 'A': [('Les valeurs d’entraide et de solidarité', 'the values of mutual help and solidarity')], 'B': [('apporter un peu de bonheur autour de moi', 'to bring a little happiness around me')]}))
Q.append(T(33, 'Iris a choisi l’Heure Partagée car elle…', 'Iris chose “l’Heure Partagée” because she…',
  {'A': ('est très occupée.', 'is very busy.'), 'B': ('parle plusieurs langues.', 'speaks several languages.'), 'C': ('vit seule à Nantes.', 'lives alone in Nantes.'), 'D': ('connaîssait déjà les bénévoles.', 'already knew the volunteers.')},
  'j’ai très peu de temps libre',
  x={'C': ('heard', 'Someone who lives alone is mentioned, but it is a lady Iris shops for.', 'Quelqu’un qui vit seul est mentionné, mais c’est une dame pour qui Iris fait les courses.', 'une dame qui vit seule')},
  dx=[('C', 'You will hear “vit seule”. Check WHO lives alone.', 'Vous entendrez « vit seule ». Vérifiez QUI vit seul.', 'une dame qui vit seule')],
  heard={'A': [('j’ai très peu de temps libre', 'I have very little free time')], 'C': [('une dame qui vit seule', 'a lady who lives alone')]}))
Q.append(T(34, 'Selon Iris, il faut encourager les gens à…', 'According to Iris, people should be encouraged to…',
  {'A': ('être plus généreux.', 'be more generous.'), 'B': ('contacter l’association.', 'contact the association.'), 'C': ('répondre aux questionnaires.', 'answer questionnaires.'), 'D': ('faire de la publicité pour l’Heure Partagée.', 'advertise “l’Heure Partagée”.')},
  'encourager les habitants de Nantes à nous contacter',
  x={'A': ('heard', 'She says people here ARE already generous.', 'Elle dit que les gens d’ici SONT déjà généreux.', 'les habitants sont généreux')},
  dx=[('A', 'You will hear “généreux”. Check whether she says people need to become so.', 'Vous entendrez « généreux ». Vérifiez si elle dit qu’il faut le devenir.', 'les habitants sont généreux')],
  heard={'B': [('encourager les habitants de Nantes à nous contacter', 'to encourage the people of Nantes to contact us')], 'A': [('les habitants sont généreux', 'the people are generous')]}))
# ---- Part 6: Alex (choose TWO)
Q.append(TWO(35, {'A': ('Cela faisait des années qu’Alex voulait s’installer à Bora-Bora.', 'Alex had wanted to settle in Bora-Bora for years.'),
  'B': ('La vie sur l’île est très différente de ce qu’Alex avait imaginé.', 'Life on the island is very different from what Alex had imagined.'),
  'C': ('Une offre d’emploi a permis à Alex de partir à Bora-Bora.', 'A job offer allowed Alex to go to Bora-Bora.'),
  'D': ('Alex a eu du mal à s’habituer à sa nouvelle vie.', 'Alex found it hard to get used to his new life.'),
  'E': ('Alex s’ennuie quelquefois à Bora-Bora.', 'Alex is sometimes bored in Bora-Bora.')},
  ['j’avais ce projet de vivre à Bora-Bora depuis plusieurs années', 'on m’a offert le poste'],
  x={'B': ('opp', 'He was NOT surprised: he already knew what to expect.', 'Il n’a PAS été surpris : il savait à quoi s’attendre.', 'je n’ai pas été surpris par la vie en arrivant'),
     'D': ('opp', 'He felt at home straight away.', 'Il s’est senti bien tout de suite.', 'Je me suis tout de suite senti bien ici'),
     'E': ('heard', 'It is the young people looking for nightlife who may get bored, not Alex.', 'Ce sont les jeunes qui cherchent une vie nocturne qui risquent de s’ennuyer, pas Alex.', 'les jeunes qui cherchent une vie nocturne palpitante risquent de s’ennuyer')},
  dx=[('B', 'You will hear that he was not surprised. Read the statement again carefully.', 'Vous entendrez qu’il n’a pas été surpris. Relisez bien l’énoncé.', 'je n’ai pas été surpris par la vie en arrivant'), ('E', 'You will hear the word “s’ennuyer”. Check WHO may get bored.', 'Vous entendrez « s’ennuyer ». Vérifiez QUI risque de s’ennuyer.', 'les jeunes qui cherchent une vie nocturne palpitante risquent de s’ennuyer')],
  heard={'A': [('j’avais ce projet de vivre à Bora-Bora depuis plusieurs années', 'I had this plan to live in Bora-Bora for several years')], 'C': [('on m’a offert le poste', 'they offered me the job')],
         'B': [('je n’ai pas été surpris par la vie en arrivant', 'I was not surprised by the life when I arrived')], 'D': [('Je me suis tout de suite senti bien ici', 'I felt at home here straight away')], 'E': [('risquent de s’ennuyer', 'may get bored')]}))
Q.append(TWO(36, {'A': ('Selon Alex, la cuisine dans laquelle il travaille est très moderne.', 'According to Alex, the kitchen he works in is very modern.'),
  'B': ('L’hôtel où Alex est employé reçoit beaucoup de jeunes couples.', 'The hotel where Alex works receives many young couples.'),
  'C': ('La chambre d’Alex a une très belle vue sur la mer.', 'Alex’s room has a very nice sea view.'),
  'D': ('Pendant ses loisirs, Alex préfère pêcher en mer.', 'In his free time, Alex prefers to go sea fishing.'),
  'E': ('Alex aimerait se payer un stage de plongée.', 'Alex would like to pay for a diving course.')},
  ['Nos clients sont surtout de jeunes mariés', 'je m’offrirais un stage de plongée'],
  x={'A': ('heard', 'The kitchen is mentioned, but the chef is demanding; nothing is said about it being modern.', 'La cuisine est mentionnée, mais le chef est exigeant ; rien n’est dit sur le fait qu’elle soit moderne.', 'le chef demande beaucoup de nous'),
     'C': ('opp', 'The guests’ rooms face the sea, but NOT his.', 'Les chambres des clients donnent sur la mer, mais PAS la sienne.', 'mais malheureusement pas la mienne'),
     'D': ('opp', 'He spends his free time swimming in the sea, not fishing.', 'Il passe son temps libre à nager dans la mer, pas à pêcher.', 'dans la mer, à nager')},
  dx=[('C', 'You will hear about the rooms and the sea. Check whose room it is.', 'Vous entendrez parler des chambres et de la mer. Vérifiez de quelle chambre il s’agit.', 'mais malheureusement pas la mienne'), ('D', 'You will hear about the sea in his free time. Listen to what he does there.', 'Vous entendrez parler de la mer pendant son temps libre. Écoutez ce qu’il y fait.', 'dans la mer, à nager')],
  heard={'B': [('Nos clients sont surtout de jeunes mariés', 'our guests are mostly young newly-weds')], 'E': [('je m’offrirais un stage de plongée', 'I would treat myself to a diving course')],
         'C': [('mais malheureusement pas la mienne', 'but unfortunately not mine')], 'D': [('dans la mer, à nager', 'in the sea, swimming')], 'A': [('le chef demande beaucoup de nous', 'the chef asks a lot of us')]}))
Q.append(TWO(37, {'A': ('Alex s’est bien renseigné avant de déménager à Bora-Bora.', 'Alex found out a lot before moving to Bora-Bora.'),
  'B': ('Alex pense qu’à Bora-Bora le climat est agréable toute l’année.', 'Alex thinks the climate in Bora-Bora is pleasant all year round.'),
  'C': ('La nourriture européenne manque parfois à Alex.', 'Alex sometimes misses European food.'),
  'D': ('Les parents d’Alex sont venus le voir quelques jours à Bora-Bora.', 'Alex’s parents came to see him for a few days in Bora-Bora.'),
  'E': ('Alex trouve les habitants de Bora-Bora très accueillants.', 'Alex finds the people of Bora-Bora very welcoming.')},
  ['j’ai demandé plein de renseignements à des gens qui vivent là-bas', 'l’accueil chaleureux des gens'],
  x={'B': ('opp', 'The wet weather in the rainy season is hard to bear.', 'Le temps humide de la saison des pluies est pénible à supporter.', 'le temps humide pendant la saison des pluies'),
     'D': ('opp', 'He hopes to share the experience with his parents ONE DAY; they have not come yet.', 'Il espère partager l’expérience avec ses parents UN JOUR ; ils ne sont pas encore venus.', 'que j’espère partager un jour avec mes parents')},
  dx=[('B', 'You will hear about the weather. Is it pleasant or hard for him?', 'Vous entendrez parler du temps. Est-ce agréable ou difficile pour lui ?', 'le temps humide pendant la saison des pluies'), ('D', 'You will hear about his parents. Check whether they have already come.', 'Vous entendrez parler de ses parents. Vérifiez s’ils sont déjà venus.', 'que j’espère partager un jour avec mes parents')],
  heard={'A': [('j’ai demandé plein de renseignements', 'I asked for lots of information')], 'E': [('l’accueil chaleureux des gens', 'the warm welcome of the people')],
         'B': [('le temps humide pendant la saison des pluies', 'the wet weather in the rainy season')], 'D': [('que j’espère partager un jour avec mes parents', 'which I hope to share one day with my parents')]}))
