# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2021 · Paper 13'; CODE = '0520/13/M/J/21'
CH_LABELS = {'c9': 'Q9–14 Village de vacances', 'c15': 'Q15–19 Sarah et le sport', 'c20': 'Q20–24 Sébastien', 'c25': 'Q25–28 Sébastien (2)', 'c29': 'Q29–34 Emma', 'c35': 'Q35–37 Lucien'}
Q = []
Q.append(P(1, 'L’Hôtel Central est à quelle distance ?', 'How far is the Hôtel Central?', {'A': ('200 m', '200 m'), 'B': ('300 m', '300 m'), 'C': ('400 m', '400 m'), 'D': ('500 m', '500 m')},
  'c’est à 300 mètres', heard={'B': [('300 mètres', '300 metres')]}))
Q.append(P(2, 'Qu’est-ce qu’on voit de votre chambre ?', 'What can you see from your room?', {'A': ('la cathédrale', 'the cathedral'), 'B': ('une fontaine', 'a fountain'), 'C': ('un marché', 'a market'), 'D': ('un jardin', 'a garden')},
  'une belle vue sur la cathédrale', heard={'A': [('la cathédrale', 'the cathedral')]}))
Q.append(P(3, 'À quelle heure ouvre le restaurant ?', 'What time does the restaurant open?', {'A': ('18h00', '6:00 pm'), 'B': ('18h15', '6:15 pm'), 'C': ('18h30', '6:30 pm'), 'D': ('18h45', '6:45 pm')},
  'à partir de 18 heures 30', heard={'C': [('18 heures 30', '6:30 pm')]}))
Q.append(P(4, 'Quel est le plat du jour ?', 'What is the dish of the day?', {'A': ('un rôti d’agneau', 'roast lamb'), 'B': ('du poisson', 'fish'), 'C': ('du poulet', 'chicken'), 'D': ('du riz', 'rice')},
  'le rôti d’agneau', heard={'A': [('le rôti d’agneau', 'the roast lamb')]}))
Q.append(P(5, 'Quelle sorte de tarte propose le serveur ?', 'What kind of tart does the waiter suggest?', {'A': ('aux pommes', 'apple'), 'B': ('aux fruits rouges', 'red fruit'), 'C': ('aux ananas', 'pineapple'), 'D': ('aux poires', 'pear')},
  'la tarte aux ananas', heard={'C': [('aux ananas', 'pineapple')]}))
Q.append(P(6, 'Quel temps fera-t-il demain matin ?', 'What will the weather be like tomorrow morning?', {'A': ('du soleil', 'sun'), 'B': ('du vent', 'wind'), 'C': ('de l’orage', 'storms'), 'D': ('des nuages', 'clouds')},
  'il y aura de l’orage', heard={'C': [('de l’orage', 'storms')]}))
Q.append(P(7, 'Quelle activité vous propose l’employée ?', 'What activity does the employee suggest?', {'A': ('une promenade', 'a walk'), 'B': ('une visite de musée', 'a museum visit'), 'C': ('une promenade en bateau', 'a boat trip'), 'D': ('une balade à vélo', 'a bike ride')},
  'faire une promenade dans le vieux quartier', heard={'A': [('une promenade', 'a walk')]}))
Q.append(P(8, 'Qu’est-ce qui ne marche pas dans votre chambre ?', 'What is not working in your room?', {'A': ('le lavabo', 'the washbasin'), 'B': ('le sèche-cheveux', 'the hairdryer'), 'C': ('le frigo', 'the fridge'), 'D': ('le chauffage', 'the heating')},
  'le chauffage ne marche pas', heard={'D': [('le chauffage', 'the heating')]}))
Q.append(P(9, 'Le village de vacances est situé :', 'The holiday village is located:', {'A': ('dans une forêt', 'in a forest'), 'B': ('à la montagne', 'in the mountains'), 'C': ('près d’un lac', 'near a lake'), 'D': ('au bord de la mer', 'by the sea')},
  'au milieu d’une très belle forêt', heard={'A': [('une très belle forêt', 'a very beautiful forest')]}))
Q.append(P(10, 'Le village est ouvert de mars à :', 'The village is open from March to:', {'A': ('juillet', 'July'), 'B': ('août', 'August'), 'C': ('septembre', 'September'), 'D': ('octobre', 'October')},
  'ouvert de mars à octobre', heard={'D': [('octobre', 'October')]}))
Q.append(P(11, 'Dans le village, il y a :', 'In the village, there is:', {'A': ('une piscine', 'a swimming pool'), 'B': ('une boulangerie', 'a bakery'), 'C': ('une laverie', 'a launderette'), 'D': ('un restaurant', 'a restaurant')},
  'une grande piscine en plein air', heard={'A': [('une grande piscine', 'a big swimming pool')]}))
Q.append(P(12, 'Le matin, le club junior offre des cours de :', 'In the morning, the junior club offers lessons in:', {'A': ('équitation', 'horse riding'), 'B': ('théâtre', 'drama'), 'C': ('dessin', 'drawing'), 'D': ('guitare', 'guitar')},
  'des cours de dessin', heard={'C': [('des cours de dessin', 'drawing lessons')]}))
Q.append(P(13, 'Le vendredi soir, il y a :', 'On Friday evening, there is:', {'A': ('une soirée dansante', 'a dance party'), 'B': ('un feu d’artifice', 'fireworks'), 'C': ('un film en plein air', 'an open-air film'), 'D': ('une disco', 'a disco')},
  'assister à une soirée dansante', heard={'A': [('une soirée dansante', 'a dance evening')]}))
Q.append(P(14, 'Le mardi matin, on peut acheter :', 'On Tuesday morning, you can buy:', {'A': ('des chocolats', 'chocolates'), 'B': ('du parfum', 'perfume'), 'C': ('des gâteaux', 'cakes'), 'D': ('des fleurs', 'flowers')},
  'vous pouvez acheter du parfum', heard={'B': [('du parfum', 'perfume')]}))
LETTER = dict(opts={'A': ('Sarah pratique très peu ce sport.', 'Sarah plays this sport very little.'), 'B': ('Sarah aimait ce sport quand elle était petite.', 'Sarah liked this sport when she was little.'),
                    'C': ('Sarah adore vraiment ce sport.', 'Sarah really loves this sport.'), 'D': ('Sarah voudrait essayer ce sport un jour.', 'Sarah would like to try this sport one day.'),
                    'E': ('Sarah doit faire ce sport à l’école.', 'Sarah has to do this sport at school.'), 'F': ('Sarah pratique ce sport en famille.', 'Sarah plays this sport with her family.')},
  who={'C': 'Le volley', 'E': 'Le basket', 'F': 'Le tennis', 'B': 'Le foot', 'A': 'La natation'},
  other=('another sport', 'un autre sport'), all=('the sports', 'aucun sport'), quote_me=True,
  heard={'C': [('le volley est la meilleure activité sportive', 'volleyball is the best sporting activity')], 'E': [('mais c’est obligatoire', 'but it’s compulsory')],
         'F': [('j’y joue presque tous les dimanches avec mon frère et', 'I play it almost every Sunday with my brother and')], 'B': [('J’aimais beaucoup ça quand j’avais 8 ans', 'I liked it a lot when I was 8')],
         'A': [('je fais de la natation seulement quand je pars en vacances', 'I only swim when I go on holiday')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'le volley est la meilleure activité sportive'))
Q.append(LET(16, LETTER['who'], 'mais c’est obligatoire'))
Q.append(LET(17, LETTER['who'], 'j’y joue presque tous les dimanches avec mon frère et'))
Q.append(LET(18, LETTER['who'], 'J’aimais beaucoup ça quand j’avais 8 ans'))
Q.append(LET(19, LETTER['who'], 'je fais de la natation seulement quand je pars en vacances'))
# ---- Sébastien 1
Q.append(T(20, 'Où est né Sébastien ?', 'Where was Sébastien born?', {'A': ('en France', 'in France'), 'B': ('au Québec', 'in Quebec'), 'C': ('aux États-Unis', 'in the United States')},
  'Je suis né au Québec', x={'A': ('opp', 'His PARENTS are of French origin; he was born in Quebec.', 'Ce sont ses PARENTS qui sont d’origine française ; lui est né au Québec.', 'mes parents sont d’origine française')},
  dx=[('A', 'You will hear “français”. Check WHO is of French origin.', 'Vous entendrez « français ». Vérifiez QUI est d’origine française.', 'mes parents sont d’origine française')],
  heard={'B': [('Je suis né au Québec', 'I was born in Quebec')], 'A': [('mes parents sont d’origine française', 'my parents are of French origin')]}))
Q.append(T(21, 'Sébastien est venu en France pour…', 'Sébastien came to France to…', {'A': ('faire de la publicité.', 'do some publicity.'), 'B': ('enregistrer un album.', 'record an album.'), 'C': ('voir des musiciens.', 'see musicians.')},
  'rencontrer mon public et donner des interviews à la radio pour parler de mon', x={'B': ('opp', 'The album is ALREADY made (“mon nouvel album”): he is here to talk about it.', 'L’album est DÉJÀ fait (« mon nouvel album ») : il vient en parler.', 'nouvel album')},
  dx=[('B', 'You will hear “l’album”. Is it being recorded or discussed?', 'Vous entendrez « l’album ». Est-il enregistré ou discuté ?', 'nouvel album')],
  heard={'A': [('rencontrer mon public et donner des interviews à la radio pour parler de mon', 'meet my audience and give radio interviews to talk about my')], 'B': [('nouvel album', 'new album')]}))
Q.append(T(22, 'Sébastien va donner des concerts…', 'Sébastien is going to give concerts…', {'A': ('demain.', 'tomorrow.'), 'B': ('cette année.', 'this year.'), 'C': ('dans deux ans.', 'in two years.')},
  'concerts cet été', x={'A': ('opp', 'Tomorrow he goes BACK to Montreal; no concerts on this trip.', 'Demain il RENTRE à Montréal ; pas de concerts pendant ce séjour.', 'je repars pour Montréal demain')},
  dx=[('A', 'You will hear “demain”. Listen to what happens tomorrow.', 'Vous entendrez « demain ». Écoutez ce qui se passe demain.', 'je repars pour Montréal demain')],
  heard={'B': [('concerts cet été', 'concerts this summer')], 'A': [('je repars pour Montréal demain', 'I’m going back to Montreal tomorrow')]}))
Q.append(T(23, 'Sébastien voulait écrire des chansons…', 'Sébastien wanted to write songs…', {'A': ('dans une autre langue.', 'in another language.'), 'B': ('en français.', 'in French.'), 'C': ('qui sont romantiques.', 'that are romantic.')},
  'une langue étrangère car ma musique a changé de style', x={'B': ('opp', 'French is his MOTHER TONGUE; he wanted something DIFFERENT.', 'Le français est sa LANGUE MATERNELLE ; il voulait quelque chose de DIFFÉRENT.', 'Ma langue maternelle est le français')},
  dx=[('B', 'You will hear “le français”. Listen to “Ma langue maternelle… mais”.', 'Vous entendrez « le français ». Écoutez « Ma langue maternelle… mais ».', 'Ma langue maternelle est le français')],
  heard={'A': [('une langue étrangère car ma musique a changé de style', 'a foreign language because my music has changed style')], 'B': [('Ma langue maternelle est le français', 'my mother tongue is French')]}))
Q.append(T(24, 'Selon Sébastien, ses fans ont commencé à…', 'According to Sébastien, his fans have started to…', {'A': ('regarder sa vidéo.', 'watch his video.'), 'B': ('écrire des messages positifs.', 'write positive messages.'), 'C': ('télécharger son album.', 'download his album.')},
  'Mes fans ont commencé à visiter mon site web pour écouter mon', x={'B': ('opp', 'He only HOPES to receive positive messages soon.', 'Il ESPÈRE seulement recevoir bientôt des messages positifs.', 'j’espère bientôt recevoir des messages positifs')},
  dx=[('B', 'You will hear “messages positifs”. Listen to “j’espère…”.', 'Vous entendrez « messages positifs ». Écoutez « j’espère… ».', 'j’espère bientôt recevoir des messages positifs')],
  heard={'C': [('Mes fans ont commencé à visiter mon site web pour écouter mon', 'my fans have started to visit my website to listen to my')], 'B': [('j’espère bientôt recevoir des messages positifs', 'I hope to receive positive messages soon')]}))
# ---- Sébastien 2
Q.append(T(25, 'Le matin, Sébastien…', 'In the morning, Sébastien…', {'A': ('se dépêche.', 'hurries.'), 'B': ('se sent fatigué.', 'feels tired.'), 'C': ('lit des livres.', 'reads books.')},
  'je lis des romans policiers avant de me', x={'A': ('opp', 'He does NOT like hurrying.', 'Il N’aime PAS se dépêcher.', 'je n’aime pas me dépêcher')},
  dx=[('A', 'You will hear “me dépêcher”. Listen to “je n’aime pas…”.', 'Vous entendrez « me dépêcher ». Écoutez « je n’aime pas… ».', 'je n’aime pas me dépêcher')],
  heard={'C': [('je lis des romans policiers avant de me', 'I read detective novels before getting')], 'A': [('je n’aime pas me dépêcher', 'I don’t like to hurry')]}))
Q.append(T(26, 'Le week-end, pour son petit déjeuner, Sébastien prend…', 'At the weekend, for breakfast, Sébastien has…', {'A': ('un plat cuisiné.', 'a cooked dish.'), 'B': ('un jus d’orange.', 'an orange juice.'), 'C': ('du pain grillé.', 'toast.')},
  'le samedi, je prépare toujours un repas chaud', x={'B': ('opp', 'Orange juice and cereal are for WEEKDAYS.', 'Jus d’orange et céréales, c’est EN SEMAINE.', 'je prends juste un jus d’orange et des céréales')},
  dx=[('B', 'You will hear “un jus d’orange”. Listen to WHEN: “en semaine”.', 'Vous entendrez « un jus d’orange ». Écoutez QUAND : « en semaine ».', 'je prends juste un jus d’orange et des céréales')],
  heard={'A': [('le samedi, je prépare toujours un repas chaud', 'on Saturdays I always prepare a hot meal')], 'B': [('je prends juste un jus d’orange et des céréales', 'I just have orange juice and cereal')]}))
Q.append(T(27, 'Après le petit déjeuner, Sébastien fait des exercices de chant…', 'After breakfast, Sébastien does singing exercises…', {'A': ('au studio.', 'in the studio.'), 'B': ('dans sa voiture.', 'in his car.'), 'C': ('en se douchant.', 'while showering.')},
  'je fais toujours mes exercices de chant quand je me douche', x={'A': ('heard', 'He goes to work at the studio AFTERWARDS.', 'Il va travailler au studio APRÈS.', 'je pars travailler au studio')},
  dx=[('A', 'You will hear “au studio”. Listen to “Puis…”.', 'Vous entendrez « au studio ». Écoutez « Puis… ».', 'je pars travailler au studio')],
  heard={'C': [('je fais toujours mes exercices de chant quand je me douche', 'I always do my singing exercises when I shower')], 'A': [('je pars travailler au studio', 'I go off to work at the studio')]}))
Q.append(T(28, 'Pour ne pas être reconnu par ses fans, Sébastien…', 'So as not to be recognised by his fans, Sébastien…', {'A': ('met des lunettes.', 'wears glasses.'), 'B': ('porte un chapeau.', 'wears a hat.'), 'C': ('évite les magasins.', 'avoids shops.')},
  'bonnet ou une casquette', x={'C': ('opp', 'He can go round the shops peacefully thanks to his hats.', 'Il peut faire les magasins tranquillement grâce à ses bonnets.', 'je peux faire les magasins')},
  dx=[('C', 'You will hear “les magasins”. Listen to “Comme ça, je peux…”.', 'Vous entendrez « les magasins ». Écoutez « Comme ça, je peux… ».', 'je peux faire les magasins')],
  heard={'B': [('bonnet ou une casquette', 'a woolly hat or a cap')], 'C': [('je peux faire les magasins', 'I can go round the shops')]}))
# ---- Emma
Q.append(T(29, 'L’Association aide des enfants qui ont…', 'The Association helps children who have…', {'A': ('besoin d’aide financière.', 'need of financial help.'), 'B': ('le désir d’apprendre.', 'the desire to learn.'), 'C': ('du mal à réussir en classe.', 'difficulty succeeding in class.'), 'D': ('un mauvais comportement.', 'bad behaviour.')},
  'ils ont des difficultés en cours', x={'A': ('heard', 'They need help, but it is about school, not money.', 'Ils ont besoin d’aide, mais pour l’école, pas pour l’argent.', 'besoin d’aide'), 'B': ('opp', 'They have LOST the desire to learn.', 'Ils ont PERDU le désir d’apprendre.', 'n’ont plus le désir d’apprendre')},
  dx=[('A', 'You will hear “besoin d’aide”. What kind of help?', 'Vous entendrez « besoin d’aide ». Quelle sorte d’aide ?', 'besoin d’aide'), ('B', 'You will hear “le désir d’apprendre”. Listen to “n’ont plus”.', 'Vous entendrez « le désir d’apprendre ». Écoutez « n’ont plus ».', 'n’ont plus le désir d’apprendre')],
  heard={'C': [('ils ont des difficultés en cours', 'they have difficulties in lessons')], 'A': [('besoin d’aide', 'need of help')], 'B': [('n’ont plus le désir d’apprendre', 'no longer have the desire to learn')]}))
Q.append(T(30, 'Quand Emma a-t-elle eu l’idée de devenir bénévole ?', 'When did Emma get the idea of becoming a volunteer?', {'A': ('en travaillant comme animatrice', 'while working as a youth leader'), 'B': ('en regardant un documentaire', 'while watching a documentary'), 'C': ('en faisant des études en faculté', 'while studying at university'), 'D': ('en passant ses examens au lycée', 'while taking her school exams')},
  'pendant mes études à l’université de Bruxelles', x={'A': ('heard', 'She worked as a youth leader AFTER her exams, but the idea came LATER, at university.', 'Elle a été animatrice APRÈS ses examens, mais l’idée est venue PLUS TARD, à l’université.', 'j’ai passé mes vacances à travailler comme animatrice'), 'D': ('heard', 'She had ALREADY passed her school exams.', 'Elle avait DÉJÀ réussi ses examens.', 'Après avoir réussi mes examens au lycée')},
  dx=[('A', 'You will hear “animatrice”. Listen to “Plus tard…”.', 'Vous entendrez « animatrice ». Écoutez « Plus tard… ».', 'j’ai passé mes vacances à travailler comme animatrice'), ('D', 'You will hear “les examens”. Listen to “Après avoir réussi”.', 'Vous entendrez « les examens ». Écoutez « Après avoir réussi ».', 'Après avoir réussi mes examens au lycée')],
  heard={'C': [('pendant mes études à l’université de Bruxelles', 'during my studies at the University of Brussels')], 'A': [('j’ai passé mes vacances à travailler comme animatrice', 'I spent my holidays working as a youth leader')], 'D': [('Après avoir réussi mes examens au lycée', 'after passing my exams at school')]}))
Q.append(T(31, 'Comment Emma a-t-elle trouvé l’Association Sourire ?', 'How did Emma find the Association Sourire?', {'A': ('Elle a vu une annonce dans un journal.', 'She saw an advert in a newspaper.'), 'B': ('Elle a suivi les conseils d’une amie.', 'She followed a friend’s advice.'), 'C': ('Sa tante lui a donné l’adresse.', 'Her aunt gave her the address.'), 'D': ('En lisant un article sur Internet.', 'By reading an article on the internet.')},
  'une copine m’a suggéré d’aller me renseigner à', x={'D': ('opp', 'She searched online for a long time but found NOTHING.', 'Elle a longtemps cherché sur Internet mais n’a RIEN trouvé.', 'J’ai longtemps cherché sur Internet mais je n’ai rien trouvé')},
  dx=[('D', 'You will hear “Internet”. Listen to “je n’ai rien trouvé”.', 'Vous entendrez « Internet ». Écoutez « je n’ai rien trouvé ».', 'J’ai longtemps cherché sur Internet mais je n’ai rien trouvé')],
  heard={'B': [('une copine m’a suggéré d’aller me renseigner à', 'a friend suggested I go and ask at')], 'D': [('J’ai longtemps cherché sur Internet mais je n’ai rien trouvé', 'I searched online for a long time but found nothing')]}))
Q.append(T(32, 'Le travail de chaque bénévole consiste à…', 'Each volunteer’s job is to…', {'A': ('soutenir un seul élève.', 'support one pupil.'), 'B': ('préparer le goûter des enfants.', 'prepare the children’s snack.'), 'C': ('accompagner les sorties scolaires.', 'go on school trips.'), 'D': ('animer des activités sportives.', 'run sports activities.')},
  'aide un enfant à faire ses devoirs', x={'B': ('opp', 'The children HAVE their snack in the canteen; volunteers do not prepare it.', 'Les enfants PRENNENT leur goûter à la cantine ; les bénévoles ne le préparent pas.', 'Les enfants commençent par prendre leur goûter à la cantine')},
  dx=[('B', 'You will hear “le goûter”. Listen to WHO has it.', 'Vous entendrez « le goûter ». Écoutez QUI le prend.', 'Les enfants commençent par prendre leur goûter à la cantine')],
  heard={'A': [('aide un enfant à faire ses devoirs', 'helps one child with their homework')], 'B': [('Les enfants commençent par prendre leur goûter à la cantine', 'the children start by having their snack in the canteen')]}))
Q.append(T(33, 'Selon Emma, depuis septembre, Julien est devenu plus…', 'According to Emma, since September, Julien has become more…', {'A': ('motivé.', 'motivated.'), 'B': ('généreux.', 'generous.'), 'C': ('gentil.', 'kind.'), 'D': ('bavard.', 'talkative.')},
  'maintenant il parle beaucoup plus avec moi', x={'C': ('opp', 'He was ALREADY very kind in September.', 'Il était DÉJÀ très gentil en septembre.', 'un élève de 10 ans très gentil')},
  dx=[('C', 'You will hear “gentil”. Was it already true in September?', 'Vous entendrez « gentil ». Était-ce déjà vrai en septembre ?', 'un élève de 10 ans très gentil')],
  heard={'D': [('maintenant il parle beaucoup plus avec moi', 'now he talks a lot more with me')], 'C': [('un élève de 10 ans très gentil', 'a very kind 10-year-old pupil')]}))
Q.append(T(34, 'Qu’est-ce que cette expérience apporte surtout à Emma ?', 'What does this experience mainly bring Emma?', {'A': ('Elle se fait de nouveaux amis.', 'She makes new friends.'), 'B': ('Elle est plus patiente avec les enfants.', 'She is more patient with children.'), 'C': ('Elle passe de bons moments.', 'She has good times.'), 'D': ('Elle pense plus aux autres.', 'She thinks more about others.')},
  'Avant, je pensais moins aux autres', x={'C': ('heard', 'Good times are a bonus, but “la chose la plus importante” is learning about herself.', 'Les bons moments sont un plus, mais « la chose la plus importante » est ce qu’elle apprend sur elle.', 'Mais on passe aussi de bons moments')},
  dx=[('C', 'You will hear “de bons moments”. Listen to “aussi”, then “la plus importante”.', 'Vous entendrez « de bons moments ». Écoutez « aussi », puis « la plus importante ».', 'Mais on passe aussi de bons moments')],
  heard={'D': [('Avant, je pensais moins aux autres', 'before, I thought less about others')], 'C': [('Mais on passe aussi de bons moments', 'but you also have good times')]}))
# ---- Lucien
Q.append(TWO(35, {'A': ('Pour Lucien, avoir un scooter représente l’indépendance.', 'For Lucien, having a scooter means independence.'), 'B': ('Lucien a décidé d’acheter son scooter l’année dernière.', 'Lucien decided to buy his scooter last year.'),
  'C': ('Le week-end, Lucien cultivait des légumes pour ses parents.', 'At weekends, Lucien grew vegetables for his parents.'), 'D': ('Lucien a commencé à dépenser moins d’argent.', 'Lucien started spending less money.'),
  'E': ('Lucien a reçu de l’argent pour son anniversaire.', 'Lucien received money for his birthday.')},
  ['le seul moyen pour moi d’être indépendant ici', 'j’ai arrêté de gaspiller mon argent'],
  x={'B': ('opp', 'He decided TWO years ago.', 'Il a décidé il y a DEUX ans.', 'j’ai décidé d’en acheter un il y a deux ans'), 'C': ('opp', 'He looked after the COWS at the farm.', 'Il s’occupait des VACHES à la ferme.', 'Je me suis occupé des vaches'), 'E': ('opp', 'He received 200 euros at CHRISTMAS.', 'Il a reçu 200 euros à NOËL.', 'J’ai aussi reçu deux cents euros à Noël')},
  dx=[('B', 'You will hear “acheter un scooter”. Listen to “il y a deux ans”.', 'Vous entendrez « acheter un scooter ». Écoutez « il y a deux ans ».', 'j’ai décidé d’en acheter un il y a deux ans'), ('E', 'You will hear “deux cents euros”. Listen to WHEN.', 'Vous entendrez « deux cents euros ». Écoutez QUAND.', 'J’ai aussi reçu deux cents euros à Noël')],
  heard={'A': [('le seul moyen pour moi d’être indépendant ici', 'the only way for me to be independent here')], 'D': [('j’ai arrêté de gaspiller mon argent', 'I stopped wasting my money')],
         'B': [('j’ai décidé d’en acheter un il y a deux ans', 'I decided to buy one two years ago')], 'C': [('Je me suis occupé des vaches', 'I looked after the cows')], 'E': [('J’ai aussi reçu deux cents euros à Noël', 'I also received two hundred euros at Christmas')]}))
Q.append(TWO(36, {'A': ('D’abord, la mère de Lucien était contre l’achat d’un scooter.', 'At first, Lucien’s mother was against buying a scooter.'), 'B': ('Lucien trouve que les conducteurs roulent lentement à la campagne.', 'Lucien thinks drivers go slowly in the country.'),
  'C': ('Le père de Lucien déteste monter à moto.', 'Lucien’s father hates riding a motorbike.'), 'D': ('Lucien a promis de s’entraîner dans une auto-école.', 'Lucien promised to train at a driving school.'),
  'E': ('Quand Lucien sortait le soir, son père l’emmenait en voiture.', 'When Lucien went out in the evening, his father drove him.')},
  ['Au départ, ma mère n’était pas d’accord', 'je lui ai fait la promesse de m’inscrire dans une auto-école'],
  x={'B': ('opp', 'He thinks drivers go FAST.', 'Il trouve que les automobilistes roulent VITE.', 'les automobilistes roulent vite ici'), 'C': ('opp', 'His father has ALWAYS had motorbikes.', 'Son père a TOUJOURS eu des motos.', 'il a toujours eu des motos'), 'E': ('opp', 'It was his MOTHER who “did the taxi”.', 'C’est sa MÈRE qui « faisait le taxi ».', 'c’était toujours elle qui faisait le taxi')},
  dx=[('B', 'You will hear “les routes de campagne”. Listen to “roulent…”.', 'Vous entendrez « les routes de campagne ». Écoutez « roulent… ».', 'les automobilistes roulent vite ici'), ('E', 'You will hear “le taxi”. Check WHO drove him.', 'Vous entendrez « le taxi ». Vérifiez QUI le conduisait.', 'c’était toujours elle qui faisait le taxi')],
  heard={'A': [('Au départ, ma mère n’était pas d’accord', 'at first, my mother didn’t agree')], 'D': [('je lui ai fait la promesse de m’inscrire dans une auto-école', 'I promised her I would enrol in a driving school')],
         'B': [('les automobilistes roulent vite ici', 'drivers go fast here')], 'C': [('il a toujours eu des motos', 'he has always had motorbikes')], 'E': [('c’était toujours elle qui faisait le taxi', 'it was always her who did the taxi')]}))
Q.append(TWO(37, {'A': ('En voyant son nouveau scooter, Lucien a été très content.', 'On seeing his new scooter, Lucien was very happy.'), 'B': ('Au début, le père de Lucien le suivait en voiture.', 'At first, Lucien’s father followed him by car.'),
  'C': ('Maintenant, la vie sociale de Lucien est meilleure.', 'Now, Lucien’s social life is better.'), 'D': ('Les parents de Lucien lui interdisent de rouler le soir.', 'Lucien’s parents forbid him to ride in the evening.'),
  'E': ('Lucien va toujours à l’école en car.', 'Lucien always goes to school by bus.')},
  ['ça a vraiment amélioré ma vie sociale', 'parce qu’il y a le car scolaire'],
  x={'A': ('opp', 'He was a bit AFRAID that day.', 'Ce jour-là, il avait un peu PEUR.', 'j’ai eu un peu peur'), 'B': ('opp', 'His father followed him by MOTORBIKE.', 'Son père le suivait à MOTO.', 'mon père m’a suivi à moto pour me surveiller'), 'D': ('opp', 'Later he got PERMISSION to go out alone.', 'Plus tard il a eu la PERMISSION de sortir seul.', 'permission de sortir tout seul')},
  dx=[('A', 'You will hear “mon scooter”. Listen to how he felt.', 'Vous entendrez « mon scooter ». Écoutez ce qu’il ressentait.', 'j’ai eu un peu peur'), ('B', 'You will hear “mon père m’a suivi”. Listen to HOW.', 'Vous entendrez « mon père m’a suivi ». Écoutez COMMENT.', 'mon père m’a suivi à moto pour me surveiller')],
  heard={'C': [('ça a vraiment amélioré ma vie sociale', 'it really improved my social life')], 'E': [('parce qu’il y a le car scolaire', 'because there is the school bus')],
         'A': [('j’ai eu un peu peur', 'I was a bit scared')], 'B': [('mon père m’a suivi à moto pour me surveiller', 'my father followed me on a motorbike to keep an eye on me')], 'D': [('permission de sortir tout seul', 'permission to go out on my own')]}))
