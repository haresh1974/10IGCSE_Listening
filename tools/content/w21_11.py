# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · Oct/Nov 2021 · Paper 11'; CODE = '0520/11/O/N/21'
CH_LABELS = {'c9': 'Q9–14 Stage sportif à Biarritz', 'c15': 'Q15–19 Hôtels en Suisse', 'c20': 'Q20–24 Matthis (golf de rue)', 'c25': 'Q25–28 Matthis (2)', 'c29': 'Q29–34 Karim', 'c35': 'Q35–37 Camille'}
Q = []
Q.append(P(1, 'À quelle heure allez-vous en ville ce matin ?', 'What time are you going into town this morning?', {'A': ('8h00', '8:00'), 'B': ('9h00', '9:00'), 'C': ('10h00', '10:00'), 'D': ('11h00', '11:00')},
  'On part à 10h ce matin', heard={'C': [('10h', '10 o’clock')]}))
Q.append(P(2, 'Qu’est-ce que vous devez prendre ?', 'What must you take?', {'A': ('un appareil photo', 'a camera'), 'B': ('un manteau', 'a coat'), 'C': ('des lunettes de soleil', 'sunglasses'), 'D': ('une écharpe', 'a scarf')},
  'n’oublie pas de prendre un manteau', heard={'B': [('un manteau', 'a coat')]}))
Q.append(P(3, 'Quel sandwich est-ce que Mila recommande ?', 'Which sandwich does Mila recommend?', {'A': ('au poulet', 'chicken'), 'B': ('au poisson', 'fish'), 'C': ('au jambon', 'ham'), 'D': ('à la salade', 'salad')},
  'Les sandwichs au jambon sont super ici', heard={'C': [('au jambon', 'ham')]}))
Q.append(P(4, 'Qu’est-ce que Mila choisit comme boisson ?', 'What does Mila choose to drink?', {'A': ('jus de cerise', 'cherry juice'), 'B': ('jus d’ananas', 'pineapple juice'), 'C': ('jus de raisin', 'grape juice'), 'D': ('jus d’orange', 'orange juice')},
  'Je vais aussi prendre un jus de raisin', heard={'C': [('un jus de raisin', 'a grape juice')]}))
Q.append(P(5, 'Où est-ce que Mila vous propose d’aller ?', 'Where does Mila suggest going?', {'A': ('au cinéma', 'to the cinema'), 'B': ('à un spectacle', 'to a show'), 'C': ('au plongeoir', 'to the diving board'), 'D': ('à la piscine', 'to the swimming pool')},
  'Tu veux aller à la piscine cet après-midi', heard={'D': [('à la piscine', 'to the swimming pool')]}))
Q.append(P(6, 'Qu’est-ce qu’il y a sur votre lit ?', 'What is on your bed?', {'A': ('un sèche-cheveux', 'a hairdryer'), 'B': ('une serviette', 'a towel'), 'C': ('un oreiller', 'a pillow'), 'D': ('du dentifrice', 'toothpaste')},
  'J’ai mis une serviette sur ton lit', heard={'B': [('une serviette', 'a towel')]}))
Q.append(P(7, 'Qu’est-ce que le père de Mila vous demande de faire ?', 'What does Mila’s father ask you to do?', {'A': ('passer l’aspirateur', 'vacuum'), 'B': ('mettre la table', 'lay the table'), 'C': ('sortir la poubelle', 'take out the bin'), 'D': ('faire la vaisselle', 'wash up')},
  'm’aider à faire la vaisselle', heard={'D': [('faire la vaisselle', 'do the washing-up')]}))
Q.append(P(8, 'De quelle activité parle le père de Mila ?', 'What activity does Mila’s father talk about?', {'A': ('les échecs', 'chess'), 'B': ('le tennis', 'tennis'), 'C': ('le piano', 'piano'), 'D': ('le basket', 'basketball')},
  'Est-ce que tu aimes jouer aux échecs', heard={'A': [('jouer aux échecs', 'playing chess')]}))
Q.append(P(9, 'Séjour pour les adolescents de plus de :', 'Stay for teenagers aged over:', {'A': ('12 ans', '12 years'), 'B': ('13 ans', '13 years'), 'C': ('14 ans', '14 years'), 'D': ('15 ans', '15 years')},
  'de 13 ans', heard={'B': [('de 13 ans', 'of 13')]}))
Q.append(P(10, 'Près de la colonie, il y a :', 'Near the holiday camp, there is:', {'A': ('une forêt', 'a forest'), 'B': ('une rivière', 'a river'), 'C': ('un lac', 'a lake'), 'D': ('des montagnes', 'mountains')},
  'à côté d’une grande forêt', heard={'A': [('une grande forêt', 'a big forest')]}))
Q.append(P(11, 'Sur la plage, on peut :', 'On the beach, you can:', {'A': ('jouer au volley', 'play volleyball'), 'B': ('faire des châteaux de sable', 'build sandcastles'), 'C': ('faire un pique-nique', 'have a picnic'), 'D': ('jouer au foot', 'play football')},
  'la plage est parfaite pour les pique-niques', heard={'C': [('les pique-niques', 'picnics')]}))
Q.append(P(12, 'L’après-midi, il y a des cours de :', 'In the afternoon, there are lessons in:', {'A': ('ski nautique', 'water-skiing'), 'B': ('canoë', 'canoeing'), 'C': ('planche à voile', 'windsurfing'), 'D': ('plongée', 'diving')},
  'donnent des cours de plongée', heard={'D': [('des cours de plongée', 'diving lessons')]}))
Q.append(P(13, 'Hébergement :', 'Accommodation:', {'A': ('un appartement', 'an apartment'), 'B': ('une tente', 'a tent'), 'C': ('un chalet', 'a chalet'), 'D': ('une caravane', 'a caravan')},
  'hébergés dans nos grands appartements modernes', heard={'A': [('grands appartements modernes', 'big modern apartments')]}))
Q.append(P(14, 'Le soir, il y a des compétitions de :', 'In the evening, there are competitions in:', {'A': ('cuisine', 'cooking'), 'B': ('chant', 'singing'), 'C': ('cartes', 'cards'), 'D': ('dessin', 'drawing')},
  'a même des compétitions de chant', heard={'B': [('des compétitions de chant', 'singing competitions')]}))
LETTER = dict(opts={'A': ('C’est bon marché.', 'It’s cheap.'), 'B': ('Certains employés sont désagréables.', 'Some staff are unpleasant.'), 'C': ('Les chambres sont sales.', 'The rooms are dirty.'),
                    'D': ('On peut se promener tout près.', 'You can walk nearby.'), 'E': ('Il y a de la place pour stationner.', 'There is room to park.'), 'F': ('Les parents de Jules apprécient son confort.', 'Jules’s parents appreciate its comfort.')},
  who={'B': 'Hôtel Mont Blanc', 'E': 'Hôtel de la Gare', 'A': 'Hôtel des Alpes', 'F': 'Hôtel du Lac', 'D': 'Hôtel Beauséjour'},
  other=('another hotel', 'un autre hôtel'), all=('the hotels', 'aucun hôtel'), quote_me=True,
  heard={'B': [('réceptionnistes ne sont pas très gentils', 'receptionists are not very nice')], 'E': [('un grand parking', 'a big car park')], 'A': [('Il n’est pas cher', 'it isn’t expensive')],
         'F': [('Mes parents aiment y aller car ils le trouvent', 'my parents like going there because they find it')], 'D': [('On peut faire de longues promenades', 'you can go for long walks')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'réceptionnistes ne sont pas très gentils'))
Q.append(LET(16, LETTER['who'], 'un grand parking'))
Q.append(LET(17, LETTER['who'], 'Il n’est pas cher'))
Q.append(LET(18, LETTER['who'], 'Mes parents aiment y aller car ils le trouvent'))
Q.append(LET(19, LETTER['who'], 'On peut faire de longues promenades'))
# ---- Matthis 1
Q.append(T(20, 'Matthis joue au golf de rue…', 'Matthis plays street golf…', {'A': ('tous les jours.', 'every day.'), 'B': ('en allant à l’école.', 'on the way to school.'), 'C': ('depuis quelques années.', 'for a few years.')},
  'je pratique ce passe-temps depuis 3 ans', x={'A': ('opp', 'Several times a WEEK, not every day.', 'Plusieurs fois par SEMAINE, pas tous les jours.', 'fois par semaine')},
  dx=[('A', 'You will hear “plusieurs fois”. Listen to “par…”.', 'Vous entendrez « plusieurs fois ». Écoutez « par… ».', 'fois par semaine')],
  heard={'C': [('je pratique ce passe-temps depuis 3 ans', 'I’ve done this hobby for 3 years')], 'A': [('fois par semaine', 'times a week')]}))
Q.append(T(21, 'Que pense Matthis du golf de rue maintenant ?', 'What does Matthis think of street golf now?', {'A': ('C’est reposant.', 'It’s relaxing.'), 'B': ('C’est original.', 'It’s original.'), 'C': ('C’est très dur.', 'It’s very hard.')},
  'maintenant je trouve ça relaxant', x={'C': ('opp', 'It was hard AT FIRST (“au début”), but not now.', 'C’était dur AU DÉBUT, mais plus maintenant.', 'Au début, j’avais des difficultés')},
  dx=[('C', 'You will hear “des difficultés”. Listen to WHEN: “Au début… mais maintenant”.', 'Vous entendrez « des difficultés ». Écoutez QUAND : « Au début… mais maintenant ».', 'Au début, j’avais des difficultés')],
  heard={'A': [('maintenant je trouve ça relaxant', 'now I find it relaxing')], 'C': [('Au début, j’avais des difficultés', 'at first I had difficulties')]}))
Q.append(T(22, 'Quand on joue au golf de rue, on ne peut pas…', 'When you play street golf, you can’t…', {'A': ('casser des objets.', 'break things.'), 'B': ('jouer au centre-ville.', 'play in the town centre.'), 'C': ('continuer s’il pleut.', 'carry on if it rains.')},
  'Il est impossible de casser quelque chose', x={'B': ('opp', 'You CAN play in town: the balls are light.', 'On PEUT jouer en ville : les balles sont légères.', 'même en ville')},
  dx=[('B', 'You will hear “en ville”. Listen to “même…”.', 'Vous entendrez « en ville ». Écoutez « même… ».', 'même en ville')],
  heard={'A': [('Il est impossible de casser quelque chose', 'it’s impossible to break anything')], 'B': [('même en ville', 'even in town')]}))
Q.append(T(23, 'Une fois, un passant a été…', 'Once, a passer-by was…', {'A': ('blessé.', 'injured.'), 'B': ('fâché.', 'angry.'), 'C': ('surpris.', 'surprised.')},
  'un passant s’est mis en colère contre moi', x={'A': ('opp', 'The passer-by only THOUGHT someone would be hurt.', 'Le passant PENSAIT seulement que quelqu’un serait blessé.', 'que j’allais blesser quelqu’un')},
  dx=[('A', 'You will hear “blesser”. Listen to “Il pensait…”.', 'Vous entendrez « blesser ». Écoutez « Il pensait… ».', 'que j’allais blesser quelqu’un')],
  heard={'B': [('un passant s’est mis en colère contre moi', 'a passer-by got angry with me')], 'A': [('que j’allais blesser quelqu’un', 'that I was going to hurt someone')]}))
Q.append(T(24, 'Selon Matthis, certains chiens…', 'According to Matthis, some dogs…', {'A': ('causent des accidents.', 'cause accidents.'), 'B': ('ont peur des joueurs.', 'are afraid of the players.'), 'C': ('prennent la balle de golf.', 'take the golf ball.')},
  'ils nous volent la balle', x={'A': ('opp', 'The players are careful so as NOT to cause accidents.', 'Les joueurs font attention POUR NE PAS causer d’accident.', 'pour ne pas causer d’accident')},
  dx=[('A', 'You will hear “causer d’accident”. Listen to “pour ne pas…”.', 'Vous entendrez « causer d’accident ». Écoutez « pour ne pas… ».', 'pour ne pas causer d’accident')],
  heard={'C': [('ils nous volent la balle', 'they steal the ball from us')], 'A': [('pour ne pas causer d’accident', 'so as not to cause an accident')]}))
# ---- Matthis 2
Q.append(T(25, 'Où Matthis préfère-t-il jouer au golf de rue ?', 'Where does Matthis prefer to play street golf?', {'A': ('dans des endroits calmes', 'in quiet places'), 'B': ('dans des zones piétonnes', 'in pedestrian areas'), 'C': ('dans le quartier où il habite', 'in the area where he lives')},
  'moi je préfère choisir des endroits tranquilles', x={'B': ('opp', 'He avoids busy tourist spots.', 'Il évite les endroits touristiques.', 'par exemple les endroits touristiques')},
  dx=[('B', 'You will hear “les endroits touristiques”. Listen to “jamais”.', 'Vous entendrez « les endroits touristiques ». Écoutez « jamais ».', 'il y a des quartiers où je ne vais jamais jouer')],
  heard={'A': [('moi je préfère choisir des endroits tranquilles', 'I prefer to choose quiet places')], 'B': [('par exemple les endroits touristiques', 'for example tourist places')]}))
Q.append(T(26, 'Avec qui Matthis joue-t-il au golf de rue ?', 'Who does Matthis play street golf with?', {'A': ('son équipe', 'his team'), 'B': ('ses amis', 'his friends'), 'C': ('sa famille', 'his family')},
  'Moi je joue juste avec des', x={'A': ('opp', '“Some” play in teams, but NOT him.', '« Certains » jouent en équipe, mais PAS lui.', 'Certains choisissent de jouer en équipe pour faire des compétitions')},
  dx=[('A', 'You will hear “en équipe”. Listen to WHO: “Certains… Moi…”.', 'Vous entendrez « en équipe ». Écoutez QUI : « Certains… Moi… ».', 'Certains choisissent de jouer en équipe pour faire des compétitions')],
  heard={'B': [('Moi je joue juste avec des', 'I just play with')], 'A': [('Certains choisissent de jouer en équipe pour faire des compétitions', 'some choose to play in teams to hold competitions')]}))
Q.append(T(27, 'Selon Matthis, pour jouer il faut parfois être…', 'According to Matthis, to play you sometimes have to be…', {'A': ('fort.', 'strong.'), 'B': ('rapide.', 'fast.'), 'C': ('patient.', 'patient.')},
  'on doit avoir de la patience', x={'B': ('opp', 'He says it is NOT a very fast game.', 'Il dit que ce n’est PAS un jeu très rapide.', 'ce n’est pas un jeu très rapide')},
  dx=[('B', 'You will hear “rapide”. Listen to “pas un jeu très…”.', 'Vous entendrez « rapide ». Écoutez « pas un jeu très… ».', 'ce n’est pas un jeu très rapide')],
  heard={'C': [('on doit avoir de la patience', 'you have to be patient')], 'B': [('ce n’est pas un jeu très rapide', 'it isn’t a very fast game')]}))
Q.append(T(28, 'Matthis aime surtout le golf de rue parce que c’est…', 'Matthis especially likes street golf because it is…', {'A': ('gratuit.', 'free.'), 'B': ('populaire.', 'popular.'), 'C': ('amusant.', 'fun.')},
  'ça ne coûte rien', x={'B': ('opp', 'Popularity is a RESULT, not what he likes most (“Mais moi, ce que j’apprécie le plus”).', 'La popularité est une CONSÉQUENCE, pas ce qu’il apprécie le plus.', 'pour ça que c’est très populaire')},
  dx=[('B', 'You will hear “populaire”. Listen to “C’est pour ça que…”.', 'Vous entendrez « populaire ». Écoutez « C’est pour ça que… ».', 'pour ça que c’est très populaire')],
  heard={'A': [('ça ne coûte rien', 'it costs nothing')], 'B': [('pour ça que c’est très populaire', 'that’s why it’s very popular')]}))
# ---- Karim
Q.append(T(29, 'Où Karim a-t-il campé le plus souvent pendant ses vacances ?', 'Where did Karim camp most often during his holiday?', {'A': ('dans un camping', 'on a campsite'), 'B': ('en pleine nature', 'in the open countryside'), 'C': ('chez un copain du lycée', 'at a school friend’s house'), 'D': ('au bord de la mer', 'by the sea')},
  'dans des bois ou dans des champs', x={'C': ('heard', 'He camped WITH school friends, not AT a friend’s house.', 'Il campait AVEC des amis du lycée, pas CHEZ un ami.', 'avec mes amis du lycée Djamel')},
  dx=[('C', 'You will hear “mes amis du lycée”. Listen to “avec”.', 'Vous entendrez « mes amis du lycée ». Écoutez « avec ».', 'avec mes amis du lycée Djamel')],
  heard={'B': [('dans des bois ou dans des champs', 'in woods or in fields')], 'C': [('avec mes amis du lycée Djamel', 'with my school friends Djamel')]}))
Q.append(T(30, 'Selon Karim, quel est l’avantage de pouvoir louer un jardin ?', 'According to Karim, what is the advantage of being able to rent a garden?', {'A': ('Le prix est réduit pour les étudiants.', 'The price is reduced for students.'), 'B': ('On a accès à Internet.', 'You have internet access.'), 'C': ('On peut utiliser une salle de bains.', 'You can use a bathroom.'), 'D': ('Il y a peu de dangers.', 'There are few dangers.')},
  'on pouvait se doucher dans leur salle de bains', x={'A': ('opp', 'They did NOT give student discounts.', 'Il n’y avait PAS de réductions pour les étudiants.', 'ils ne faisaient pas de réductions pour les étudiants')},
  dx=[('A', 'You will hear “les étudiants”. Listen to “ne faisaient pas de”.', 'Vous entendrez « les étudiants ». Écoutez « ne faisaient pas de ».', 'ils ne faisaient pas de réductions pour les étudiants')],
  heard={'C': [('on pouvait se doucher dans leur salle de bains', 'we could shower in their bathroom')], 'A': [('ils ne faisaient pas de réductions pour les étudiants', 'they didn’t give discounts to students')]}))
Q.append(T(31, 'Qu’est-ce que Karim a apprécié le plus pendant ses vacances ?', 'What did Karim enjoy the most during his holiday?', {'A': ('Découvrir de nouveaux paysages.', 'Discovering new landscapes.'), 'B': ('Allumer des feux de camp.', 'Lighting campfires.'), 'C': ('Trouver des fruits de saison.', 'Finding seasonal fruit.'), 'D': ('Vivre plus simplement.', 'Living more simply.')},
  'd’apprécier les choses simples comme les couchers de soleil', x={'B': ('heard', 'Nice, but “Mais surtout” points to something else as the best.', 'Sympa, mais « Mais surtout » annonce autre chose.', 'les feux de camp qu’Alphonse allumait le soir'), 'C': ('heard', 'Nice, but “Mais surtout” points to something else as the best.', 'Sympa, mais « Mais surtout » annonce autre chose.', 'trouvait des fraises sauvages dans l’herbe')},
  dx=[('B', 'You will hear “les feux de camp”. Listen for “Mais surtout”.', 'Vous entendrez « les feux de camp ». Écoutez « Mais surtout ».', 'les feux de camp qu’Alphonse allumait le soir'), ('C', 'You will hear “fraises sauvages”. Listen for “Mais surtout”.', 'Vous entendrez « fraises sauvages ». Écoutez « Mais surtout ».', 'trouvait des fraises sauvages dans l’herbe')],
  heard={'D': [('d’apprécier les choses simples comme les couchers de soleil', 'to appreciate simple things like sunsets')], 'B': [('les feux de camp qu’Alphonse allumait le soir', 'the campfires Alphonse lit in the evening')], 'C': [('trouvait des fraises sauvages dans l’herbe', 'found wild strawberries in the grass')]}))
Q.append(T(32, 'Une nuit, Karim a…', 'One night, Karim…', {'A': ('décidé d’aller au village.', 'decided to go to the village.'), 'B': ('dû sécher ses vêtements.', 'had to dry his clothes.'), 'C': ('téléphoné à ses parents.', 'phoned his parents.'), 'D': ('trouvé plein d’eau dans la tente.', 'found lots of water in the tent.')},
  'la pluie était entrée dans la tente', x={'A': ('opp', 'It was DJAMEL who went to the village.', 'C’est DJAMEL qui est allé au village.', 'il a dû aller au village le plus proche'), 'B': ('opp', 'It was DJAMEL’s clothes that were wet.', 'Ce sont les vêtements de DJAMEL qui étaient mouillés.', 'pour demander à un habitant s’il pouvait sécher ses vêtements')},
  dx=[('A', 'You will hear “au village”. Check WHO went.', 'Vous entendrez « au village ». Vérifiez QUI y est allé.', 'il a dû aller au village le plus proche'), ('B', 'You will hear “sécher ses vêtements”. Check WHOSE clothes.', 'Vous entendrez « sécher ses vêtements ». Vérifiez DE QUI.', 'pour demander à un habitant s’il pouvait sécher ses vêtements')],
  heard={'D': [('la pluie était entrée dans la tente', 'the rain had got into the tent')], 'A': [('il a dû aller au village le plus proche', 'he had to go to the nearest village')], 'B': [('pour demander à un habitant s’il pouvait sécher ses vêtements', 'to ask a resident if he could dry his clothes')]}))
Q.append(T(33, 'Qu’est-ce que les gens des villages donnaient à Karim et ses amis ?', 'What did people in the villages give Karim and his friends?', {'A': ('du fromage', 'cheese'), 'B': ('une boisson chaude', 'a hot drink'), 'C': ('des hamburgers', 'hamburgers'), 'D': ('de la limonade', 'lemonade')},
  'ils nous apportaient souvent un café bien chaud', x={'A': ('opp', 'They BOUGHT cheese at the market; it wasn’t given.', 'Ils ont ACHETÉ des fromages au marché ; on ne les leur a pas donnés.', 'plusieurs fromages au marché')},
  dx=[('A', 'You will hear “fromages”. Listen to the verb: “acheté”.', 'Vous entendrez « fromages ». Écoutez le verbe : « acheté ».', 'plusieurs fromages au marché')],
  heard={'B': [('ils nous apportaient souvent un café bien chaud', 'they often brought us a nice hot coffee')], 'A': [('plusieurs fromages au marché', 'several cheeses at the market')]}))
Q.append(T(34, 'L’année prochaine, que voudraient faire Karim et ses amis ?', 'Next year, what would Karim and his friends like to do?', {'A': ('Écrire un blog sur les réseaux sociaux.', 'Write a blog on social media.'), 'B': ('Loger dans des auberges de jeunesse.', 'Stay in youth hostels.'), 'C': ('Laisser leur portable chez eux.', 'Leave their phones at home.'), 'D': ('Explorer un autre pays.', 'Explore another country.')},
  'on va partir sans portable et sans', x={'D': ('opp', 'They will explore other REGIONS, not another country.', 'Ils explorent d’autres RÉGIONS, pas un autre pays.', 'On a encore d’autres régions à explorer')},
  dx=[('D', 'You will hear “explorer”. Listen to WHAT: “régions”.', 'Vous entendrez « explorer ». Écoutez QUOI : « régions ».', 'On a encore d’autres régions à explorer')],
  heard={'C': [('on va partir sans portable et sans', 'we’re going to leave without a mobile and without')], 'D': [('On a encore d’autres régions à explorer', 'we still have other regions to explore')]}))
# ---- Camille
Q.append(TWO(35, {'A': ('Camille habite à Tahiti depuis plusieurs années.', 'Camille has lived in Tahiti for several years.'), 'B': ('La mère de Camille connaissait déjà cette île.', 'Camille’s mother already knew this island.'),
  'C': ('Selon Camille, les jeunes Tahitiens ne veulent pas travailler.', 'According to Camille, young Tahitians don’t want to work.'), 'D': ('Le père de Camille est infirmier.', 'Camille’s father is a nurse.'),
  'E': ('Camille trouve son travail ennuyeux.', 'Camille finds her job boring.')},
  ['cette île magnifique qu’elle avait visitée quand elle', 'on cherche du travail comme infirmier'],
  x={'A': ('opp', 'They arrived only ONE year ago.', 'Ils sont arrivés il y a seulement UN an.', 'nous sommes arrivés à Tahiti il y a un an'), 'C': ('opp', 'Young people COMPLAIN they can’t find work; that is not the same as refusing.', 'Les jeunes SE PLAIGNENT de ne pas trouver de travail ; ce n’est pas refuser.', 'se plaignent de ne pas trouver facilement du travail')},
  dx=[('A', 'You will hear “à Tahiti”. Listen to “il y a…”.', 'Vous entendrez « à Tahiti ». Écoutez « il y a… ».', 'nous sommes arrivés à Tahiti il y a un an'), ('C', 'You will hear “du travail”. Listen to “se plaignent”.', 'Vous entendrez « du travail ». Écoutez « se plaignent ».', 'se plaignent de ne pas trouver facilement du travail')],
  heard={'B': [('cette île magnifique qu’elle avait visitée quand elle', 'a beautiful island she had visited when she')], 'D': [('on cherche du travail comme infirmier', 'you look for work as a nurse')],
         'A': [('nous sommes arrivés à Tahiti il y a un an', 'we arrived in Tahiti a year ago')], 'C': [('se plaignent de ne pas trouver facilement du travail', 'complain about not finding work easily')]}))
Q.append(TWO(36, {'A': ('Camille n’a pas besoin de porter de veste à Tahiti.', 'Camille doesn’t need to wear a jacket in Tahiti.'), 'B': ('Camille préférait vivre dans le sud de la France.', 'Camille preferred living in the south of France.'),
  'C': ('Au marché, Camille aime surtout acheter des souvenirs de l’île.', 'At the market, Camille especially likes buying souvenirs of the island.'), 'D': ('Les touristes aiment beaucoup les grosses vagues.', 'Tourists really like the big waves.'),
  'E': ('Selon Camille, les touristes à Tahiti sont polis.', 'According to Camille, tourists in Tahiti are polite.')},
  ['je ne mets jamais de veste', 'ce qui plaît aux touristes c’est le surf parce qu’ici les vagues sont énormes'],
  x={'B': ('opp', 'Papeete only RESEMBLES a small town in the south of France; she doesn’t say she preferred it.', 'Papeete RESSEMBLE seulement à une petite ville du sud de la France.', 'elle ressemble à une petite ville du sud de la France'), 'C': ('opp', 'It is the TOURISTS who love buying souvenirs.', 'Ce sont les TOURISTES qui adorent acheter des souvenirs.', 'Les touristes adorent y acheter des souvenirs de l’île')},
  dx=[('B', 'You will hear “le sud de la France”. Listen to “elle ressemble à”.', 'Vous entendrez « le sud de la France ». Écoutez « elle ressemble à ».', 'elle ressemble à une petite ville du sud de la France'), ('C', 'You will hear “des souvenirs”. Check WHO buys them.', 'Vous entendrez « des souvenirs ». Vérifiez QUI les achète.', 'Les touristes adorent y acheter des souvenirs de l’île')],
  heard={'A': [('je ne mets jamais de veste', 'I never wear a jacket')], 'D': [('ce qui plaît aux touristes c’est le surf parce qu’ici les vagues sont énormes', 'what tourists like is surfing because the waves here are huge')],
         'B': [('elle ressemble à une petite ville du sud de la France', 'it looks like a small town in the south of France')], 'C': [('Les touristes adorent y acheter des souvenirs de l’île', 'tourists love buying souvenirs of the island there')], 'E': [('pas ça poli mais moi ça ne me gêne pas', 'not polite but it doesn’t bother me')]}))
Q.append(TWO(37, {'A': ('Camille prend souvent les transports publics.', 'Camille often takes public transport.'), 'B': ('Le matin, la circulation est mauvaise.', 'In the morning, the traffic is bad.'),
  'C': ('Selon Camille, l’air est pur à Tahiti.', 'According to Camille, the air is clean in Tahiti.'), 'D': ('Les cours de Léna commencent à 7 heures du matin.', 'Léna’s lessons start at 7 in the morning.'),
  'E': ('Camille voudrait avoir plus de temps libre.', 'Camille would like to have more free time.')},
  ['souvent des embouteillages quand les gens partent travailler', 'plus que moi, elle en a de la chance'],
  x={'A': ('opp', 'There is LITTLE public transport.', 'Il y a PEU de transports publics.', 'il y a peu de transports publics ici'), 'C': ('opp', 'She says vehicles POLLUTE the air.', 'Elle dit que les véhicules POLLUENT l’air.', 'tous ces véhicules polluent l’air'), 'D': ('opp', 'Léna’s first lesson is at 7:30, not 7:00.', 'Le premier cours de Léna est à 7 h 30, pas 7 h.', '7 heures et demie, elle a horreur de ça')},
  dx=[('A', 'You will hear “les transports publics”. Listen to “peu de”.', 'Vous entendrez « les transports publics ». Écoutez « peu de ».', 'il y a peu de transports publics ici'), ('D', 'You will hear “7 heures”. Listen to “et demie”.', 'Vous entendrez « 7 heures ». Écoutez « et demie ».', '7 heures et demie, elle a horreur de ça')],
  heard={'B': [('souvent des embouteillages quand les gens partent travailler', 'often traffic jams when people leave for work')], 'E': [('plus que moi, elle en a de la chance', 'much more than me, she’s lucky to have it')],
         'A': [('il y a peu de transports publics ici', 'there is little public transport here')], 'C': [('tous ces véhicules polluent l’air', 'all these vehicles pollute the air')], 'D': [('7 heures et demie, elle a horreur de ça', 'half past seven, she hates it')]}))
