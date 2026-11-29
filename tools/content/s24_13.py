# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2024 · Paper 13'; CODE = '0520/13/M/J/24'
CH_LABELS = {'c9': 'Q9–14 Voyage à Marseille', 'c15': 'Q15–19 Cédric', 'c20': 'Q20–24 Adam', 'c25': 'Q25–28 Adam (parcours)', 'c29': 'Q29–34 Thalia', 'c35': 'Q35–37 Joseph'}
Q = []
Q.append(P(1, 'À quelle heure finit le film ?', 'What time does the film finish?', {'A': ('18:05', '6:05 pm'), 'B': ('18:10', '6:10 pm'), 'C': ('18:15', '6:15 pm'), 'D': ('18:20', '6:20 pm')},
  'à 18 heures 15', heard={'C': [('à 18 heures 15', 'at 6:15 pm')]}))
Q.append(P(2, 'Qu’est-ce que l’employée vous propose ?', 'What does the employee offer you?', {'A': ('la glace', 'ice cream'), 'B': ('les bonbons', 'sweets'), 'C': ('les chips', 'crisps'), 'D': ('le pop-corn', 'popcorn')},
  'des glaces à tous les parfums', heard={'A': [('des glaces à tous les parfums', 'ice creams in every flavour')]}))
Q.append(P(3, 'Qu’est-ce que vous avez laissé à la caisse ?', 'What did you leave at the till?', {'A': ('les clés', 'keys'), 'B': ('la carte de crédit', 'credit card'), 'C': ('la monnaie', 'coins'), 'D': ('le billet', 'ticket')},
  'votre carte de crédit', heard={'B': [('votre carte de crédit', 'your credit card')]}))
Q.append(P(4, 'Quel genre de film préfère Sophie ?', 'What kind of film does Sophie prefer?', {'A': ('le dessin animé', 'cartoon'), 'B': ('le film d’horreur', 'horror film'), 'C': ('la comédie', 'comedy'), 'D': ('la science-fiction', 'science fiction')},
  'les films de science-fiction', heard={'D': [('les films de science-fiction', 'science-fiction films')]}))
Q.append(P(5, 'Où sont les toilettes ?', 'Where are the toilets?', {'A': ('près de la fenêtre', 'by the window'), 'B': ('près de la sortie', 'by the exit'), 'C': ('près de l’ascenseur', 'by the lift'), 'D': ('près de l’escalier', 'by the stairs')},
  'à côté de l’escalier', heard={'D': [('à côté de l’escalier', 'next to the stairs')]}))
Q.append(P(6, 'Quelle activité veut faire Sophie ?', 'Which activity does Sophie want to do?', {'A': ('le basket', 'basketball'), 'B': ('l’escalade', 'climbing'), 'C': ('le badminton', 'badminton'), 'D': ('la natation', 'swimming')},
  'jouer au badminton', heard={'C': [('jouer au badminton', 'play badminton')]}))
Q.append(P(7, 'Qu’est-ce que Sophie va prendre comme boisson ?', 'What drink will Sophie have?', {'A': ('le café', 'coffee'), 'B': ('la boisson gazeuse', 'fizzy drink'), 'C': ('le chocolat chaud', 'hot chocolate'), 'D': ('le jus de fruit', 'fruit juice')},
  'un chocolat chaud', heard={'C': [('un chocolat chaud', 'a hot chocolate')]}))
Q.append(P(8, 'Quel moyen de transport Sophie utilise-t-elle ?', 'Which transport does Sophie use?', {'A': ('le tramway', 'tram'), 'B': ('le taxi', 'taxi'), 'C': ('le bus', 'bus'), 'D': ('le métro', 'metro')},
  'le tramway', heard={'A': [('le tramway', 'the tram')]}))
Q.append(P(9, 'Le voyage scolaire est en :', 'The school trip is in:', {'A': ('mars', 'March'), 'B': ('avril', 'April'), 'C': ('mai', 'May'), 'D': ('juin', 'June')},
  'au mois de mai', heard={'C': [('au mois de mai', 'in the month of May')]}))
Q.append(P(10, 'Pendant la semaine, vous irez :', 'During the week, you will go:', {'A': ('en classe', 'to lessons'), 'B': ('au théâtre', 'to the theatre'), 'C': ('en ville', 'into town'), 'D': ('au zoo', 'to the zoo')},
  'Vous allez les accompagner en cours de français', heard={'A': [('en cours de français', 'to French lessons')]}))
Q.append(P(11, 'Activité le samedi soir :', 'Saturday evening activity:', {'A': ('la danse', 'dancing'), 'B': ('le cirque', 'circus'), 'C': ('les feux d’artifice', 'fireworks'), 'D': ('le bowling', 'bowling')},
  'bowling tous ensemble', heard={'D': [('bowling tous ensemble', 'bowling all together')]}))
Q.append(P(12, 'Durée de la croisière en bateau :', 'Length of the boat cruise:', {'A': ('2 heures', '2 hours'), 'B': ('3 heures', '3 hours'), 'C': ('4 heures', '4 hours'), 'D': ('5 heures', '5 hours')},
  'une croisière en bateau de 3 heures', heard={'B': [('de 3 heures', 'of 3 hours')]}))
Q.append(P(13, 'N’oubliez pas :', 'Don’t forget:', {'A': ('la casquette', 'cap'), 'B': ('la crème solaire', 'sun cream'), 'C': ('les sandales', 'sandals'), 'D': ('les lunettes de soleil', 'sunglasses')},
  'de la crème solaire', heard={'B': [('de la crème solaire', 'sun cream')]}))
Q.append(P(14, 'Prenez de l’argent pour acheter :', 'Take money to buy:', {'A': ('un T-shirt', 'a T-shirt'), 'B': ('un magazine', 'a magazine'), 'C': ('une bouteille d’eau', 'a bottle of water'), 'D': ('une carte postale', 'a postcard')},
  'acheter un T-shirt en souvenir', heard={'A': [('un T-shirt en souvenir', 'a T-shirt as a souvenir')]}))
LETTER = dict(opts={'A': ('voudrait acheter un nouveau portable.', 'would like to buy a new mobile phone.'), 'B': ('pense que Cédric est trop connecté.', 'thinks Cédric is too connected.'),
                    'C': ('trouve Internet dangereux.', 'finds the internet dangerous.'), 'D': ('partage des photos.', 'shares photos.'),
                    'E': ('regarde des films sur sa tablette.', 'watches films on his/her tablet.'), 'F': ('aime se promener dans la nature.', 'likes walking in nature.')},
  who={'B': 'Le père de Cédric', 'F': 'Stéphanie', 'C': 'La mère de Cédric', 'D': 'Marc', 'A': 'Cédric'},
  other=('another person', 'une autre personne'), all=('the people', 'aucune des personnes'), quote_me=True,
  heard={'B': [('je passe trop de temps sur les réseaux sociaux', 'I spend too much time on social media')], 'F': [('elle préfère faire des balades en forêt', 'she prefers going for walks in the forest')],
         'C': [('un article sur les dangers des réseaux', 'an article about the dangers of social networks')], 'D': [('Il adore poster des selfies du Canada', 'he loves posting selfies from Canada')], 'A': [('J’aimerais le remplacer', 'I would like to replace it')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'je passe trop de temps sur les réseaux sociaux'))
Q.append(LET(16, LETTER['who'], 'elle préfère faire des balades en forêt'))
Q.append(LET(17, LETTER['who'], 'un article sur les dangers des réseaux'))
Q.append(LET(18, LETTER['who'], 'Il adore poster des selfies du Canada'))
Q.append(LET(19, LETTER['who'], 'J’aimerais le remplacer'))
# ---- Adam, part 1
Q.append(T(20, 'Pour ce soir, Adam va préparer…', 'For this evening, Adam is going to prepare…', {'A': ('un plat végétarien.', 'a vegetarian dish.'), 'B': ('du poisson.', 'fish.'), 'C': ('une sauce épicée.', 'a spicy sauce.')},
  'option végétarienne, il y aura des lasagnes', x={'B': ('opp', 'He THOUGHT of fish but decided on lamb instead.', 'Il PENSAIT faire du poisson mais a choisi l’agneau.', 'Je pensais faire du poisson, mais finalement')},
  dx=[('B', 'You will hear “du poisson”. Listen to “mais finalement…”.', 'Vous entendrez « du poisson ». Écoutez « mais finalement… ».', 'Je pensais faire du poisson, mais finalement')],
  heard={'A': [('option végétarienne, il y aura des lasagnes', 'vegetarian option, there will be lasagne')], 'B': [('Je pensais faire du poisson, mais finalement', 'I was thinking of fish, but in the end')]}))
Q.append(T(21, 'Quelle occasion spéciale va être célébrée au dîner surprise ?', 'What special occasion will be celebrated at the surprise dinner?', {'A': ('un départ en retraite', 'a retirement'), 'B': ('des fiançailles', 'an engagement'), 'C': ('un anniversaire', 'a birthday')},
  'un dîner surprise pour l’anniversaire', x={'A': ('heard', 'The retirement is a DIFFERENT table: a client with colleagues.', 'La retraite, c’est une AUTRE table : un client avec ses collègues.', 'un client fête sa retraite')},
  dx=[('A', 'You will hear “retraite”. Check which table it concerns.', 'Vous entendrez « retraite ». Vérifiez de quelle table il s’agit.', 'un client fête sa retraite')],
  heard={'C': [('un dîner surprise pour l’anniversaire', 'a surprise dinner for the birthday')], 'A': [('un client fête sa retraite', 'a customer is celebrating his retirement')]}))
Q.append(T(22, 'Selon Adam, les serveurs…', 'According to Adam, the waiters…', {'A': ('travaillent rapidement.', 'work quickly.'), 'B': ('ont beaucoup d’expérience.', 'have a lot of experience.'), 'C': ('sont toujours très élégants.', 'are always very smart.')},
  'nos serveurs sont accueillants et rapides', x={'B': ('opp', 'It is a NEW team.', 'C’est une NOUVELLE équipe.', 'C’est une nouvelle équipe')},
  dx=[('B', 'You will hear “équipe”. Listen to the adjective before it.', 'Vous entendrez « équipe ». Écoutez l’adjectif avant.', 'C’est une nouvelle équipe')],
  heard={'A': [('nos serveurs sont accueillants et rapides', 'our waiters are welcoming and quick')], 'B': [('C’est une nouvelle équipe', 'it is a new team')]}))
Q.append(T(23, 'En cuisine, Adam et ses sous-chefs ont besoin de…', 'In the kitchen, Adam and his sous-chefs need to…', {'A': ('suivre les recettes.', 'follow the recipes.'), 'B': ('faire plusieurs pauses.', 'take several breaks.'), 'C': ('communiquer entre eux.', 'communicate with each other.')},
  'Nous communiquons bien', x={'B': ('opp', 'They do NOT have a minute of rest.', 'Ils n’ont PAS une minute de repos.', 'On n’a pas une minute de repos')},
  dx=[('B', 'You will hear “repos”. Listen for “pas une minute”.', 'Vous entendrez « repos ». Écoutez « pas une minute ».', 'On n’a pas une minute de repos')],
  heard={'C': [('Nous communiquons bien', 'we communicate well')], 'B': [('On n’a pas une minute de repos', 'we do not have a minute’s rest')]}))
Q.append(T(24, 'Adam dit que les crêpes de la cheffe pâtissière sont…', 'Adam says the pastry chef’s pancakes are…', {'A': ('très originales.', 'very original.'), 'B': ('vraiment excellentes.', 'really excellent.'), 'C': ('bien présentées.', 'well presented.')},
  'elles sont délicieuses', x={'A': ('heard', '“Très original” describes the LEMON MILLE-FEUILLE, not the pancakes.', '« Très original » décrit le MILLE-FEUILLE AU CITRON, pas les crêpes.', 'un mille-feuille au citron très original')},
  dx=[('A', 'You will hear “très original”. Check WHICH dessert it describes.', 'Vous entendrez « très original ». Vérifiez QUEL dessert il décrit.', 'un mille-feuille au citron très original')],
  heard={'B': [('elles sont délicieuses', 'they are delicious')], 'A': [('un mille-feuille au citron très original', 'a very original lemon mille-feuille')]}))
# ---- Adam, part 2
Q.append(T(25, 'Adam a…', 'Adam…', {'A': ('toujours été très gourmand.', 'has always been very greedy.'), 'B': ('travaillé dans un restaurant en Italie.', 'worked in a restaurant in Italy.'), 'C': ('appris à cuisiner avec sa mère.', 'learned to cook with his mother.')},
  'en cuisinant avec elle', heard={'C': [('en cuisinant avec elle', 'by cooking with her')]}))
Q.append(T(26, 'À l’école de cuisine, Adam était considéré comme un apprenti…', 'At cooking school, Adam was considered an apprentice who was…', {'A': ('sérieux.', 'serious.'), 'B': ('créatif.', 'creative.'), 'C': ('timide.', 'shy.')},
  'l’apprenti le plus consciencieux de l’école', x={'B': ('heard', 'It was the CHEFS he trained with who were known for creativity.', 'Ce sont LES CHEFS chez qui il a fait des stages qui étaient créatifs.', 'des chefs connus pour leur créativité')},
  dx=[('B', 'You will hear “créativité”. Check WHO is known for it.', 'Vous entendrez « créativité ». Vérifiez QUI en est connu.', 'des chefs connus pour leur créativité')],
  heard={'A': [('l’apprenti le plus consciencieux de l’école', 'the most conscientious apprentice at the school')], 'B': [('des chefs connus pour leur créativité', 'chefs known for their creativity')]}))
Q.append(T(27, 'Adam est ravi quand les clients…', 'Adam is delighted when customers…', {'A': ('le remercient en partant.', 'thank him as they leave.'), 'B': ('sont satisfaits de leur repas.', 'are pleased with their meal.'), 'C': ('reviennent dans son restaurant.', 'come back to his restaurant.')},
  'j’aime que les clients rentrent chez eux contents', heard={'B': [('rentrent chez eux contents', 'go home happy')]}))
Q.append(T(28, 'Adam…', 'Adam…', {'A': ('va souvent en vacances en famille.', 'often goes on holiday with his family.'), 'B': ('a de longues journées de travail.', 'has long working days.'), 'C': ('se repose en écoutant la radio.', 'relaxes by listening to the radio.')},
  'je suis toujours très occupé et je rentre tard le soir', x={'A': ('opp', 'His family would like more holidays, but it is NOT possible.', 'Sa famille aimerait plus de vacances, mais ce n’est PAS possible.', 'Malheureusement, ce n’est pas possible')},
  dx=[('A', 'You will hear “vacances”. Listen to “Malheureusement…”.', 'Vous entendrez « vacances ». Écoutez « Malheureusement… ».', 'Malheureusement, ce n’est pas possible')],
  heard={'B': [('je suis toujours très occupé et je rentre tard le soir', 'I am always very busy and get home late at night')], 'A': [('Malheureusement, ce n’est pas possible', 'unfortunately it is not possible')]}))
# ---- Thalia
Q.append(T(29, 'Thalia…', 'Thalia…', {'A': ('habite à Mana depuis 15 ans.', 'has lived in Mana for 15 years.'), 'B': ('est la comptable de l’association Mana Vert.', 'is the accountant of the Mana Vert association.'), 'C': ('trouvait son métier d’avocate stressant.', 'found her job as a lawyer stressful.'), 'D': ('a fait un long voyage récemment.', 'has made a long journey recently.')},
  'j’étais très stressée', x={'A': ('opp', 'She came back to Mana 5 years ago.', 'Elle est retournée à Mana il y a 5 ans.', 'il y a 5 ans, j’ai décidé de retourner à Mana'), 'B': ('opp', 'She is the PRESIDENT of the association.', 'Elle en est la PRÉSIDENTE.', 'dont je suis maintenant la présidente')},
  dx=[('A', 'You will hear “Mana”. Listen to the number of years: “il y a…”.', 'Vous entendrez « Mana ». Écoutez le nombre d’années : « il y a… ».', 'il y a 5 ans, j’ai décidé de retourner à Mana'), ('B', 'You will hear “l’association Mana Vert”. Listen to her role.', 'Vous entendrez « l’association Mana Vert ». Écoutez son rôle.', 'dont je suis maintenant la présidente')],
  heard={'C': [('j’étais très stressée', 'I was very stressed')], 'A': [('il y a 5 ans, j’ai décidé de retourner à Mana', '5 years ago I decided to go back to Mana')], 'B': [('dont je suis maintenant la présidente', 'of which I am now the president')]}))
Q.append(T(30, 'Thalia pense que la Guyane…', 'Thalia thinks that French Guiana…', {'A': ('est d’une grande beauté.', 'is of great beauty.'), 'B': ('a un climat humide.', 'has a humid climate.'), 'C': ('a peu d’espèces animales.', 'has few animal species.'), 'D': ('est menacée par la déforestation.', 'is threatened by deforestation.')},
  'le plus bel endroit', x={'C': ('opp', 'It has MANY animal species.', 'Elle a de NOMBREUSES espèces d’animaux.', 'ses plantes variées et ses nombreuses'), 'D': ('opp', 'It is threatened by POLLUTION, not deforestation.', 'Elle est menacée par la POLLUTION, pas la déforestation.', 'incomparable est menacé par la')},
  dx=[('C', 'You will hear “espèces d’animaux”. Listen to the adjective: “nombreuses”.', 'Vous entendrez « espèces d’animaux ». Écoutez l’adjectif : « nombreuses ».', 'ses plantes variées et ses nombreuses'), ('D', 'You will hear “menacé”. Listen to what it is threatened by.', 'Vous entendrez « menacé ». Écoutez par quoi.', 'incomparable est menacé par la')],
  heard={'A': [('le plus bel endroit', 'the most beautiful place')], 'C': [('ses plantes variées et ses nombreuses', 'its varied plants and its many')], 'D': [('incomparable est menacé par la', 'incomparable is threatened by')]}))
Q.append(T(31, 'Selon Thalia, les habitants de Mana doivent avant tout…', 'According to Thalia, the people of Mana must above all…', {'A': ('faire plus de recyclage.', 'recycle more.'), 'B': ('utiliser moins de plastique.', 'use less plastic.'), 'C': ('éviter de cueillir les fleurs.', 'avoid picking flowers.'), 'D': ('prendre les transports en commun.', 'use public transport.')},
  'réduire leur utilisation d’emballages', x={'A': ('heard', 'Recycling is one example of ecological gestures; “surtout” = plastic.', 'Le recyclage est un exemple de gestes écologiques ; « surtout » = le plastique.', 'comme le recyclage')},
  dx=[('A', 'You will hear “le recyclage”. Listen to “Mais surtout…”.', 'Vous entendrez « le recyclage ». Écoutez « Mais surtout… ».', 'comme le recyclage')],
  heard={'B': [('réduire leur utilisation d’emballages', 'reduce their use of packaging')], 'A': [('comme le recyclage', 'such as recycling')]}))
Q.append(T(32, 'Que dit Thalia à propos de la fête de l’année dernière ?', 'What does Thalia say about last year’s festival?', {'A': ('Un groupe de danseurs a fait un spectacle.', 'A group of dancers put on a show.'), 'B': ('L’atmosphère était très joyeuse.', 'The atmosphere was very cheerful.'), 'C': ('Des peintres étaient présents.', 'Painters were there.'), 'D': ('Il y a eu un orage en fin de soirée.', 'There was a storm late in the evening.')},
  'Les gens ont chanté', x={'A': ('opp', 'It was a MUSIC group, not dancers.', 'C’était un groupe de MUSIQUE, pas des danseurs.', 'un groupe de musique traditionnelle'), 'C': ('opp', 'Artists will come at the NEXT festival, in the autumn.', 'Les artistes viendront à la PROCHAINE fête, à l’automne.', 'La prochaine fête sera à l’automne')},
  dx=[('A', 'You will hear “un groupe”. Listen to the type of group.', 'Vous entendrez « un groupe ». Écoutez le type de groupe.', 'un groupe de musique traditionnelle'), ('C', 'You will hear “peinture”. Listen to which festival: “La prochaine…”.', 'Vous entendrez « peinture ». Écoutez quelle fête : « La prochaine… ».', 'La prochaine fête sera à l’automne')],
  heard={'B': [('Les gens ont chanté', 'people sang')], 'A': [('un groupe de musique traditionnelle', 'a traditional music group')], 'C': [('La prochaine fête sera à l’automne', 'the next festival will be in the autumn')]}))
Q.append(T(33, 'Les bénévoles de l’association…', 'The association’s volunteers…', {'A': ('travaillent tous à temps complet.', 'all work full time.'), 'B': ('ont besoin de plus d’outils.', 'need more tools.'), 'C': ('font des formations en ligne.', 'do online training.'), 'D': ('informent les habitants.', 'inform the inhabitants.')},
  'pour faire passer notre message aux', x={'A': ('opp', 'Some work full time, others PART time.', 'Certains travaillent à temps plein, d’autres À MI-TEMPS.', 'à temps plein ou à mi-temps')},
  dx=[('A', 'You will hear “à temps plein”. Listen to the rest of the sentence.', 'Vous entendrez « à temps plein ». Écoutez la suite de la phrase.', 'à temps plein ou à mi-temps')],
  heard={'D': [('pour faire passer notre message aux', 'to get our message across to')], 'A': [('à temps plein ou à mi-temps', 'full time or part time')]}))
Q.append(T(34, 'Le projet actuel de Thalia se concentre sur…', 'Thalia’s current project focuses on…', {'A': ('la propreté des eaux.', 'the cleanness of the water.'), 'B': ('les déchets ménagers.', 'household waste.'), 'C': ('la protection des oiseaux.', 'the protection of birds.'), 'D': ('la pollution de l’air.', 'air pollution.')},
  'une opération de nettoyage des eaux', heard={'A': [('une opération de nettoyage des eaux', 'an operation to clean the waters')]}))
# ---- Joseph (choose TWO)
Q.append(TWO(35, {'A': ('Quand il était petit, Joseph aimait jouer dans les champs.', 'When he was little, Joseph liked playing in the fields.'), 'B': ('Joseph et son grand-père étaient très proches.', 'Joseph and his grandfather were very close.'),
  'C': ('Joseph a choisi d’être docteur pour aider sa famille.', 'Joseph chose to be a doctor to help his family.'), 'D': ('D’après Joseph, les études de médecine sont difficiles.', 'According to Joseph, medical studies are difficult.'),
  'E': ('Joseph sera content de travailler à l’hôpital l’année prochaine.', 'Joseph will be pleased to work at the hospital next year.')},
  ['On s’entendait très bien', 'J’ai vraiment hâte de commencer'],
  x={'C': ('heard', 'He wanted to be a doctor because of his grandfather: “une tradition familiale”, not to help his family.', 'Il voulait être médecin grâce à son grand-père : « une tradition familiale », pas pour aider sa famille.', 'continuer une tradition familiale'), 'D': ('opp', 'He finds his studies EXCITING.', 'Il trouve ses études PALPITANTES.', 'je trouve mes études palpitantes')},
  dx=[('C', 'You will hear “tradition familiale”. Listen to why he chose medicine.', 'Vous entendrez « tradition familiale ». Écoutez pourquoi il a choisi la médecine.', 'continuer une tradition familiale'), ('D', 'You will hear “mes études”. Listen to the adjective.', 'Vous entendrez « mes études ». Écoutez l’adjectif.', 'je trouve mes études palpitantes')],
  heard={'B': [('On s’entendait très bien', 'we got on very well')], 'E': [('J’ai vraiment hâte de commencer', 'I really can’t wait to start')],
         'C': [('continuer une tradition familiale', 'to continue a family tradition')], 'D': [('je trouve mes études palpitantes', 'I find my studies exciting')]}))
Q.append(TWO(36, {'A': ('La biologie est un sujet qui passionne Joseph.', 'Biology is a subject Joseph is passionate about.'), 'B': ('Joseph se relaxe en lisant des B.D.', 'Joseph relaxes by reading comics.'),
  'C': ('Joseph doit choisir sa spécialité cette année.', 'Joseph must choose his speciality this year.'), 'D': ('Les parents de Joseph pensent qu’il devrait devenir chirurgien.', 'Joseph’s parents think he should become a surgeon.'),
  'E': ('La médecine du sport intéresse beaucoup Joseph.', 'Joseph is very interested in sports medicine.')},
  ['je suis fasciné par les êtres vivants', 'médecine du sport car je suis très sportif'],
  x={'B': ('opp', 'In his free time he reads BOOKS ABOUT THE HUMAN BODY.', 'Pendant son temps libre il lit des LIVRES SUR LE CORPS HUMAIN.', 'à lire des livres sur le corps'), 'C': ('opp', 'He still has TWO YEARS to choose.', 'Il lui reste ENCORE DEUX ANS pour choisir.', 'il me reste encore deux ans')},
  dx=[('B', 'You will hear “lire”. Listen to WHAT he reads.', 'Vous entendrez « lire ». Écoutez CE QU’il lit.', 'à lire des livres sur le corps'), ('C', 'You will hear “choisir”. Listen to “il me reste encore…”.', 'Vous entendrez « choisir ». Écoutez « il me reste encore… ».', 'il me reste encore deux ans')],
  heard={'A': [('je suis fasciné par les êtres vivants', 'I am fascinated by living things')], 'E': [('médecine du sport car je suis très sportif', 'sports medicine because I am very sporty')],
         'B': [('à lire des livres sur le corps', 'reading books about the body')], 'C': [('il me reste encore deux ans', 'I still have two years left')]}))
Q.append(TWO(37, {'A': ('Joseph dit que l’université de Montpellier a une excellente réputation.', 'Joseph says Montpellier university has an excellent reputation.'), 'B': ('Selon Joseph, les professeurs donnent beaucoup de conseils.', 'According to Joseph, the professors give a lot of advice.'),
  'C': ('Joseph a prêté son vélo à un autre étudiant.', 'Joseph has lent his bike to another student.'), 'D': ('L’hôpital de Los Angeles a offert un job d’été à Joseph.', 'The Los Angeles hospital has offered Joseph a summer job.'),
  'E': ('Joseph adorerait vivre en Californie.', 'Joseph would love to live in California.')},
  ['c’est la meilleure de la région', 'je m’installerai en Californie un jour'],
  x={'C': ('opp', 'He is USING a friend’s bike; he has not lent his own.', 'Il SE SERT du vélo d’un copain ; il n’a pas prêté le sien.', 'je me sers du vélo d’un copain'), 'D': ('heard', 'The two hospitals are twinned; no summer job is mentioned.', 'Les deux hôpitaux sont jumelés ; aucun job d’été n’est mentionné.', 'jumelé avec un hôpital à Los Angeles')},
  dx=[('C', 'You will hear “le vélo”. Check WHOSE bike it is.', 'Vous entendrez « le vélo ». Vérifiez À QUI il est.', 'je me sers du vélo d’un copain'), ('D', 'You will hear “Los Angeles”. Listen to what the hospitals have in common: “jumelé”.', 'Vous entendrez « Los Angeles ». Écoutez ce que les hôpitaux ont en commun : « jumelé ».', 'jumelé avec un hôpital à Los Angeles')],
  heard={'A': [('c’est la meilleure de la région', 'it is the best in the region')], 'E': [('je m’installerai en Californie un jour', 'I will settle in California one day')],
         'C': [('je me sers du vélo d’un copain', 'I am using a friend’s bike')], 'D': [('jumelé avec un hôpital à Los Angeles', 'twinned with a hospital in Los Angeles')]}))
