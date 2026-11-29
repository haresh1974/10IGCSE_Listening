# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · Oct/Nov 2021 · Paper 12'; CODE = '0520/12/O/N/21'
CH_LABELS = {'c9': 'Q9–14 Voyage en Guadeloupe', 'c15': 'Q15–19 Les amis de Sarah', 'c20': 'Q20–24 Florian (cuisine)', 'c25': 'Q25–28 Florian (2)', 'c29': 'Q29–34 Lilou', 'c35': 'Q35–37 Amir'}
Q = []
Q.append(P(1, 'Aujourd’hui, quel temps fait-il ?', 'What is the weather like today?', {'A': ('du soleil', 'sun'), 'B': ('du vent', 'wind'), 'C': ('chaud', 'hot'), 'D': ('de la pluie', 'rain')},
  'il y a beaucoup de vent', heard={'B': [('beaucoup de vent', 'a lot of wind')]}))
Q.append(P(2, 'Ce matin, qu’est-ce qui est en promotion ?', 'What is on special offer this morning?', {'A': ('des bonbons', 'sweets'), 'B': ('une glace', 'an ice cream'), 'C': ('des boissons', 'drinks'), 'D': ('des sardines', 'tinned fish')},
  'une promotion sur les bonbons', heard={'A': [('les bonbons', 'the sweets')]}))
Q.append(P(3, 'À quelle heure allez-vous arriver au port ?', 'What time will you arrive at the port?', {'A': ('9h30', '9:30'), 'B': ('10h30', '10:30'), 'C': ('11h30', '11:30'), 'D': ('12h30', '12:30')},
  'arriver au port à 9h30', heard={'A': [('à 9h30', 'at 9:30')]}))
Q.append(P(4, 'Qu’est-ce que la serveuse vous propose ?', 'What does the waitress suggest?', {'A': ('du poulet', 'chicken'), 'B': ('une pizza', 'a pizza'), 'C': ('des pâtes', 'pasta'), 'D': ('des saucisses', 'sausages')},
  'Je vous propose les saucisses', heard={'D': [('les saucisses', 'the sausages')]}))
Q.append(P(5, 'Combien coûte le déjeuner ?', 'How much does lunch cost?', {'A': ('30 €', '30 €'), 'B': ('40 €', '40 €'), 'C': ('50 €', '50 €'), 'D': ('60 €', '60 €')},
  'Ça fait 50 euros en tout', heard={'C': [('50 euros', '50 euros')]}))
Q.append(P(6, 'Où se trouve votre hôtel ?', 'Where is your hotel?', {'A': ('plan A', 'map A'), 'B': ('plan B', 'map B'), 'C': ('plan C', 'map C'), 'D': ('plan D', 'map D')},
  'C’est la deuxième rue à droite', heard={'C': [('la deuxième rue à droite', 'the second street on the right')]}))
Q.append(P(7, 'Qu’est-ce qu’il y a dans votre chambre ?', 'What is there in your room?', {'A': ('une douche', 'a shower'), 'B': ('un frigo', 'a fridge'), 'C': ('un fer à repasser', 'an iron'), 'D': ('une cafetière', 'a coffee machine')},
  'une belle chambre avec douche', heard={'A': [('avec douche', 'with a shower')]}))
Q.append(P(8, 'Demain, qu’est-ce que le réceptionniste vous recommande de voir ?', 'Tomorrow, what does the receptionist recommend you see?', {'A': ('la ville', 'the town'), 'B': ('le zoo', 'the zoo'), 'C': ('le château', 'the castle'), 'D': ('l’aquarium', 'the aquarium')},
  'je vous recommande d’aller voir l’aquarium', heard={'D': [('l’aquarium', 'the aquarium')]}))
Q.append(P(9, 'Rendez-vous :', 'Meeting point:', {'A': ('à la gare routière', 'at the bus station'), 'B': ('devant l’école', 'in front of the school'), 'C': ('à l’aéroport', 'at the airport'), 'D': ('au restaurant', 'at the restaurant')},
  'nous avons rendez-vous à l’aéroport à 8', heard={'C': [('à l’aéroport', 'at the airport')]}))
Q.append(P(10, 'Il ne faut pas oublier :', 'Don’t forget:', {'A': ('la crème solaire', 'sun cream'), 'B': ('l’argent', 'money'), 'C': ('le passeport', 'the passport'), 'D': ('un chapeau', 'a hat')},
  'n’oubliez pas de mettre de la crème solaire', heard={'A': [('la crème solaire', 'sun cream')]}))
Q.append(P(11, 'Les chambres d’hôtel ont :', 'The hotel rooms have:', {'A': ('une télévision', 'a television'), 'B': ('un balcon', 'a balcony'), 'C': ('le wifi', 'wifi'), 'D': ('une baignoire', 'a bath')},
  'Toutes les chambres ont un balcon', heard={'B': [('un balcon', 'a balcony')]}))
Q.append(P(12, 'Vendredi, dégustation de :', 'Friday, tasting of:', {'A': ('fruits', 'fruit'), 'B': ('fromage', 'cheese'), 'C': ('confiture', 'jam'), 'D': ('chocolat', 'chocolate')},
  'une dégustation de chocolat à l’usine de', heard={'D': [('une dégustation de chocolat', 'a chocolate tasting')]}))
Q.append(P(13, 'Samedi, excursion en :', 'Saturday, excursion by:', {'A': ('petit train', 'little train'), 'B': ('vélo', 'bike'), 'C': ('voiture', 'car'), 'D': ('bateau', 'boat')},
  'en petit train', heard={'A': [('en petit train', 'by little train')]}))
Q.append(P(14, 'L’après-midi, on peut apprendre à :', 'In the afternoon, you can learn to:', {'A': ('jouer aux échecs', 'play chess'), 'B': ('peindre', 'paint'), 'C': ('faire de la planche à voile', 'windsurf'), 'D': ('jouer au tennis', 'play tennis')},
  'apprendre à faire de la planche à voile', heard={'C': [('de la planche à voile', 'windsurfing')]}))
LETTER = dict(opts={'A': ('joue d’un instrument de musique.', 'plays a musical instrument.'), 'B': ('doit rester couché(e).', 'has to stay in bed.'), 'C': ('a beaucoup de travail scolaire.', 'has a lot of schoolwork.'),
                    'D': ('a des problèmes avec ses parents.', 'has problems with their parents.'), 'E': ('a un nouvel animal domestique.', 'has a new pet.'), 'F': ('se prépare pour une compétition sportive.', 'is preparing for a sports competition.')},
  who={'C': 'Manon', 'B': 'Arthur', 'A': 'Jade', 'F': 'Aurélien', 'E': 'Camille'},
  other=('another friend', 'un(e) autre ami(e)'), all=('the friends', 'aucun(e) ami(e)'), quote_me=True,
  heard={'C': [('a plein de devoirs à faire tous les soirs', 'has loads of homework every evening')], 'B': [('il doit se reposer', 'he has to rest')], 'A': [('elle devait aller à son cours de guitare', 'she had to go to her guitar lesson')],
         'F': [('Il s’entraîne pour un match de rugby', 'he is training for a rugby match')], 'E': [('un petit chat adorable', 'an adorable little cat')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'a plein de devoirs à faire tous les soirs'))
Q.append(LET(16, LETTER['who'], 'il doit se reposer'))
Q.append(LET(17, LETTER['who'], 'elle devait aller à son cours de guitare'))
Q.append(LET(18, LETTER['who'], 'Il s’entraîne pour un match de rugby'))
Q.append(LET(19, LETTER['who'], 'un petit chat adorable'))
# ---- Florian 1
Q.append(T(20, 'Les voisins de Florian…', 'Florian’s neighbours…', {'A': ('mangent souvent ses plats.', 'often eat his dishes.'), 'B': ('déjeunent chez lui d’habitude.', 'usually have lunch at his place.'), 'C': ('font de la cuisine chaque jour.', 'cook every day.')},
  'Beaucoup de mes voisins, par exemple, achètent', x={'C': ('opp', 'It is FLORIAN who cooks every day, not the neighbours.', 'C’est FLORIAN qui cuisine tous les jours, pas ses voisins.', 'Oui, tous les jours mais pas seulement pour moi')},
  dx=[('C', 'You will hear “tous les jours”. Check WHO cooks.', 'Vous entendrez « tous les jours ». Vérifiez QUI cuisine.', 'Oui, tous les jours mais pas seulement pour moi')],
  heard={'A': [('Beaucoup de mes voisins, par exemple, achètent', 'many of my neighbours, for example, buy')], 'C': [('Oui, tous les jours mais pas seulement pour moi', 'yes, every day but not only for me')]}))
Q.append(T(21, 'Florian utilise un site internet pour…', 'Florian uses a website to…', {'A': ('trouver des recettes.', 'find recipes.'), 'B': ('vendre des repas.', 'sell meals.'), 'C': ('acheter des produits.', 'buy products.')},
  'qui veulent vendre leurs', x={'C': ('opp', 'Other people use the site to BUY his dishes; he uses it to sell.', 'D’autres personnes l’utilisent pour ACHETER ; lui, il vend.', 'avec d’autres personnes qui veulent les acheter')},
  dx=[('C', 'You will hear “acheter”. Check WHO wants to buy.', 'Vous entendrez « acheter ». Vérifiez QUI veut acheter.', 'avec d’autres personnes qui veulent les acheter')],
  heard={'B': [('qui veulent vendre leurs', 'who want to sell their')], 'C': [('avec d’autres personnes qui veulent les acheter', 'with other people who want to buy them')]}))
Q.append(T(22, 'Dans ses dépliants, Florian…', 'In his leaflets, Florian…', {'A': ('met des photos.', 'puts photos.'), 'B': ('offre des réductions.', 'offers discounts.'), 'C': ('donne des renseignements.', 'gives information.')},
  'expliquent le genre de', x={'A': ('opp', 'The photos are in his NEWSPAPER adverts, not the leaflets.', 'Les photos sont dans ses ANNONCES de journaux, pas dans les dépliants.', 'dans les journaux avec quelques photos')},
  dx=[('A', 'You will hear “photos”. Listen to WHERE: “dans les journaux”.', 'Vous entendrez « photos ». Écoutez OÙ : « dans les journaux ».', 'dans les journaux avec quelques photos')],
  heard={'C': [('expliquent le genre de', 'explain the kind of')], 'A': [('dans les journaux avec quelques photos', 'in the newspapers with a few photos')]}))
Q.append(T(23, 'Chaque jour, Florian propose…', 'Every day, Florian offers…', {'A': ('une entrée.', 'a starter.'), 'B': ('un plat du jour.', 'a dish of the day.'), 'C': ('des salades.', 'salads.')},
  'je propose un plat principal et un dessert', x={'A': ('opp', 'He offers NO starters.', 'Il ne propose PAS d’entrées.', 'mais pas d’entrées')},
  dx=[('A', 'You will hear “entrées”. Listen to “pas d’…”.', 'Vous entendrez « entrées ». Écoutez « pas d’… ».', 'mais pas d’entrées')],
  heard={'B': [('je propose un plat principal et un dessert', 'I offer a main course and a dessert')], 'A': [('mais pas d’entrées', 'but no starters')]}))
Q.append(T(24, 'La plupart des clients de Florian…', 'Most of Florian’s customers…', {'A': ('vivent à la campagne.', 'live in the countryside.'), 'B': ('viennent en voiture.', 'come by car.'), 'C': ('habitent tout près.', 'live very close.')},
  'La plupart de mes clients vivent dans mon quartier', x={'B': ('opp', 'Only SOME come by car; most walk.', 'Seulement CERTAINS viennent en voiture ; la plupart viennent à pied.', 'mais certains doivent venir en voiture')},
  dx=[('B', 'You will hear “en voiture”. Listen to “certains” (= some).', 'Vous entendrez « en voiture ». Écoutez « certains ».', 'mais certains doivent venir en voiture')],
  heard={'C': [('La plupart de mes clients vivent dans mon quartier', 'most of my customers live in my neighbourhood')], 'B': [('mais certains doivent venir en voiture', 'but some have to come by car')]}))
# ---- Florian 2
Q.append(T(25, 'Selon Florian, les gens apprécient…', 'According to Florian, people like…', {'A': ('ses pâtisseries variées.', 'his varied pastries.'), 'B': ('sa tarte au sucre.', 'his sugar pie.'), 'C': ('son poisson grillé.', 'his grilled fish.')},
  'Les gens adorent ma tarte au sucre', x={'A': ('heard', 'He PREFERS pastry, but what people love is the sugar pie.', 'Il PRÉFÈRE la pâtisserie, mais ce que les gens adorent, c’est la tarte au sucre.', 'Je préfère la pâtisserie')},
  dx=[('A', 'You will hear “la pâtisserie”. Listen to who “prefers” it.', 'Vous entendrez « la pâtisserie ». Écoutez qui la « préfère ».', 'Je préfère la pâtisserie')],
  heard={'B': [('Les gens adorent ma tarte au sucre', 'people love my sugar pie')], 'A': [('Je préfère la pâtisserie', 'I prefer pastry')]}))
Q.append(T(26, 'Florian conseille de mettre la nourriture…', 'Florian advises putting the food…', {'A': ('dans une boîte.', 'in a box.'), 'B': ('au frais.', 'in the cool.'), 'C': ('au four.', 'in the oven.')},
  'il faut mettre la nourriture au frigo', x={'A': ('heard', 'The food comes OUT of its box, then goes in the fridge.', 'On SORT la nourriture de sa boîte, puis on la met au frigo.', 'quand on la sort de sa boîte')},
  dx=[('A', 'You will hear “sa boîte”. Listen to “sort de”.', 'Vous entendrez « sa boîte ». Écoutez « sort de ».', 'quand on la sort de sa boîte')],
  heard={'B': [('il faut mettre la nourriture au frigo', 'you must put the food in the fridge')], 'A': [('quand on la sort de sa boîte', 'when you take it out of its box')]}))
Q.append(T(27, 'Qu’est-ce que les clients de Florian aiment le plus ?', 'What do Florian’s customers like the most?', {'A': ('Il utilise des légumes de saison.', 'He uses seasonal vegetables.'), 'B': ('Il propose une cuisine végétarienne.', 'He offers vegetarian cooking.'), 'C': ('Il fait tous ses plats lui-même.', 'He makes all his dishes himself.')},
  'surtout le fait que je prépare tout chez moi', x={'A': ('heard', 'Seasonal vegetables are liked, but “surtout” (especially) points to something else.', 'Les légumes de saison plaisent, mais « surtout » annonce autre chose.', 'les légumes de saison bien sûr mais surtout')},
  dx=[('A', 'You will hear “légumes de saison”. Listen for “mais surtout”.', 'Vous entendrez « légumes de saison ». Écoutez « mais surtout ».', 'les légumes de saison bien sûr mais surtout')],
  heard={'C': [('surtout le fait que je prépare tout chez moi', 'especially the fact that I prepare everything at home')], 'A': [('les légumes de saison bien sûr mais surtout', 'seasonal vegetables of course but above all')]}))
Q.append(T(28, 'Hier, M. Béliveau a été…', 'Yesterday, Mr Béliveau was…', {'A': ('très content.', 'very pleased.'), 'B': ('surpris.', 'surprised.'), 'C': ('en retard.', 'late.')},
  'il était ravi de mon', x={'B': ('opp', 'It was FLORIAN who was surprised.', 'C’est FLORIAN qui a été surpris.', 'J’ai été surpris car d’habitude c’est')},
  dx=[('B', 'You will hear “surpris”. Check WHO was surprised.', 'Vous entendrez « surpris ». Vérifiez QUI était surpris.', 'J’ai été surpris car d’habitude c’est')],
  heard={'A': [('il était ravi de mon', 'he was delighted with my')], 'B': [('J’ai été surpris car d’habitude c’est', 'I was surprised because usually he is')]}))
# ---- Lilou
Q.append(T(29, 'Pourquoi Lilou trouve-t-elle difficile de partir en vacances en famille ?', 'Why does Lilou find it hard to go on holiday as a family?', {'A': ('Son chien lui manque tout le temps.', 'She misses her dog all the time.'), 'B': ('Elle a beaucoup de frères et sœurs.', 'She has many brothers and sisters.'), 'C': ('Elle préférerait voyager avec ses amis.', 'She would prefer to travel with friends.'), 'D': ('On lui demande de s’occuper du bébé.', 'She is asked to look after the baby.')},
  'je suis l’aînée d’une famille nombreuse', x={'A': ('opp', 'The dog COMES ALONG on the trip; she doesn’t miss it.', 'Le chien VIENT avec eux ; il ne lui manque pas.', 'Et en plus, on emmène le chien')},
  dx=[('A', 'You will hear “le chien”. Listen to the verb: “on emmène”.', 'Vous entendrez « le chien ». Écoutez le verbe : « on emmène ».', 'Et en plus, on emmène le chien')],
  heard={'B': [('je suis l’aînée d’une famille nombreuse', 'I am the eldest of a large family')], 'A': [('Et en plus, on emmène le chien', 'and what’s more, we take the dog')]}))
Q.append(T(30, 'L’hiver dernier, Jean a…', 'Last winter, Jean…', {'A': ('fait du ski.', 'went skiing.'), 'B': ('trouvé un job.', 'found a job.'), 'C': ('préparé des examens.', 'prepared for exams.'), 'D': ('logé dans un chalet.', 'stayed in a chalet.')},
  'il devait réviser pour ses', x={'A': ('opp', 'The FAMILY went skiing; Jean did NOT come.', 'La FAMILLE a fait du ski ; Jean n’est PAS venu.', 'on est allé faire du ski dans les Alpes'), 'D': ('opp', 'The family stayed in a chalet; Jean did not come.', 'La famille a logé dans un chalet ; Jean n’est pas venu.', 'dans un chalet')},
  dx=[('A', 'You will hear “du ski”. Check WHO went.', 'Vous entendrez « du ski ». Vérifiez QUI y est allé.', 'on est allé faire du ski dans les Alpes'), ('D', 'You will hear “un chalet”. Listen to “Jean n’est pas venu”.', 'Vous entendrez « un chalet ». Écoutez « Jean n’est pas venu ».', 'dans un chalet')],
  heard={'C': [('il devait réviser pour ses', 'he had to revise for his')], 'A': [('on est allé faire du ski dans les Alpes', 'we went skiing in the Alps')], 'D': [('dans un chalet', 'in a chalet')]}))
Q.append(T(31, 'Pendant le voyage, les jumeaux…', 'During the journey, the twins…', {'A': ('ont chanté.', 'sang.'), 'B': ('se sont mal entendus.', 'didn’t get on.'), 'C': ('ont joué aux cartes.', 'played cards.'), 'D': ('ont voulu s’arrêter au supermarché.', 'wanted to stop at the supermarket.')},
  'pas arrêté de se disputer', x={'A': ('opp', 'It was the little SISTER who sang.', 'C’est la petite SŒUR qui a chanté.', 'ma petite sœur a chanté pendant des heures'), 'D': ('heard', 'The shopping was bought BEFORE leaving.', 'Les courses ont été faites AVANT de partir.', 'les provisions qu’on avait achetées au supermarché')},
  dx=[('A', 'You will hear “a chanté”. Check WHO sang.', 'Vous entendrez « a chanté ». Vérifiez QUI a chanté.', 'ma petite sœur a chanté pendant des heures'), ('D', 'You will hear “au supermarché”. Listen to “avant de partir”.', 'Vous entendrez « au supermarché ». Écoutez « avant de partir ».', 'les provisions qu’on avait achetées au supermarché')],
  heard={'B': [('pas arrêté de se disputer', 'didn’t stop arguing')], 'A': [('ma petite sœur a chanté pendant des heures', 'my little sister sang for hours')], 'D': [('les provisions qu’on avait achetées au supermarché', 'the food we had bought at the supermarket')]}))
Q.append(T(32, 'Qu’est-ce qui était long à trouver ?', 'What took a long time to find?', {'A': ('l’école de ski', 'the ski school'), 'B': ('des chaussures de ski', 'ski boots'), 'C': ('un moniteur pour les petits', 'an instructor for the little ones'), 'D': ('un restaurant pour le dîner', 'a restaurant for dinner')},
  'des chaussures de ski car il fallait trouver la bonne taille', x={'A': ('opp', 'They got to the ski school QUICKLY.', 'Ils sont arrivés à l’école de ski RAPIDEMENT.', 'rapidement passé à l’école de ski')},
  dx=[('A', 'You will hear “l’école de ski”. Listen to “rapidement”.', 'Vous entendrez « l’école de ski ». Écoutez « rapidement ».', 'rapidement passé à l’école de ski')],
  heard={'B': [('des chaussures de ski car il fallait trouver la bonne taille', 'ski boots because they had to find the right size')], 'A': [('rapidement passé à l’école de ski', 'quickly moved on to the ski school')]}))
Q.append(T(33, 'Cette année, pour les vacances, Lilou va…', 'This year, for the holidays, Lilou is going to…', {'A': ('gagner de l’argent.', 'earn money.'), 'B': ('aller chez sa cousine.', 'go to her cousin’s.'), 'C': ('partir loin de chez elle.', 'go far from home.'), 'D': ('faire des sorties d’une journée.', 'go on day trips.')},
  'mais seulement pour la journée', x={'C': ('opp', 'They are NOT going far.', 'Ils ne vont PAS loin.', 'on ne va pas aller loin')},
  dx=[('C', 'You will hear “aller loin”. Listen to “on ne va pas”.', 'Vous entendrez « aller loin ». Écoutez « on ne va pas ».', 'on ne va pas aller loin')],
  heard={'D': [('mais seulement pour la journée', 'but only for the day')], 'C': [('on ne va pas aller loin', 'we’re not going far')]}))
Q.append(T(34, 'Que fait la mère de Lilou pour faire plaisir à ses enfants ?', 'What does Lilou’s mother do to please her children?', {'A': ('Elle leur demande de proposer des idées.', 'She asks them to suggest ideas.'), 'B': ('Elle organise des activités à la maison.', 'She organises activities at home.'), 'C': ('Elle invite leurs amis à manger.', 'She invites their friends to eat.'), 'D': ('Elle leur demande de voter.', 'She asks them to vote.')},
  'On vote tous en écrivant l’idée que nous préférons sur', x={'A': ('opp', 'The MOTHER proposes the list of ideas; the children vote.', 'C’est la MÈRE qui propose la liste ; les enfants votent.', 'ma mère nous propose une liste d’idées')},
  dx=[('A', 'You will hear “une liste d’idées”. Check WHO suggests it.', 'Vous entendrez « une liste d’idées ». Vérifiez QUI la propose.', 'ma mère nous propose une liste d’idées')],
  heard={'D': [('On vote tous en écrivant l’idée que nous préférons sur', 'we all vote by writing the idea we prefer on')], 'A': [('ma mère nous propose une liste d’idées', 'my mother gives us a list of ideas')]}))
# ---- Amir
Q.append(TWO(35, {'A': ('Amir a commencé sa formation à 18 ans.', 'Amir started his training at 18.'), 'B': ('Le père d’Amir travaille comme photographe.', 'Amir’s father works as a photographer.'),
  'C': ('Amir a toujours voulu être organisateur de mariages.', 'Amir always wanted to be a wedding planner.'), 'D': ('Les écoles de mariage sont assez nouvelles en France.', 'Wedding schools are fairly new in France.'),
  'E': ('Selon Amir, la mode est importante dans son travail.', 'According to Amir, fashion is important in his work.')},
  ['toujours rêvé d’organiser des mariages', 'n’existent pas depuis longtemps en France'],
  x={'A': ('opp', 'He did NOT start straight away at 18.', 'Il n’a PAS commencé tout de suite à 18 ans.', 'je n’ai pas commencé ma formation tout de suite à l’âge de 18 ans'), 'B': ('opp', 'He was a florist like his father (not a photographer; HE was the photographer).', 'Son père est fleuriste ; c’est LUI qui a été photographe.', 'j’ai été fleuriste comme mon père'), 'E': ('opp', 'It is wedding SCHOOLS that are fashionable, not fashion that matters in his work.', 'Ce sont les ÉCOLES de mariage qui sont à la mode.', 'très à la mode actuellement')},
  dx=[('A', 'You will hear “18 ans”. Listen to “pas… tout de suite”.', 'Vous entendrez « 18 ans ». Écoutez « pas… tout de suite ».', 'je n’ai pas commencé ma formation tout de suite à l’âge de 18 ans'), ('B', 'You will hear “photographe”. Listen to “comme mon père”.', 'Vous entendrez « photographe ». Écoutez « comme mon père ».', 'j’ai été fleuriste comme mon père')],
  heard={'C': [('toujours rêvé d’organiser des mariages', 'always dreamed of organising weddings')], 'D': [('n’existent pas depuis longtemps en France', 'haven’t existed for long in France')],
         'A': [('je n’ai pas commencé ma formation tout de suite à l’âge de 18 ans', 'I didn’t start my training right away at 18')], 'B': [('j’ai été fleuriste comme mon père', 'I was a florist like my father')], 'E': [('très à la mode actuellement', 'very fashionable at the moment')]}))
Q.append(TWO(36, {'A': ('Amir a appris à choisir les menus pour le mariage.', 'Amir learned to choose the menus for the wedding.'), 'B': ('Amir sait maintenant faire de beaux bouquets de fleurs.', 'Amir now knows how to make beautiful bouquets.'),
  'C': ('Amir préfère mettre des vêtements de couleur.', 'Amir prefers to wear coloured clothes.'), 'D': ('Selon Amir, le travail d’organisateur est amusant.', 'According to Amir, the planner’s job is fun.'),
  'E': ('Grâce au travail d’Amir, les mariés peuvent se relaxer.', 'Thanks to Amir’s work, the couple can relax.')},
  ['comment faire des bouquets magnifiques', 'sont plus décontractés pendant la cérémonie et la fête'],
  x={'A': ('opp', 'He learned to choose the table DECORATION, not the menus.', 'Il a appris à choisir la DÉCORATION des tables, pas les menus.', 'comment choisir la décoration des tables pour un mariage'), 'C': ('opp', 'Colours must match the clothes the COUPLE chose; he doesn’t talk about his own clothes.', 'Les couleurs doivent aller avec les vêtements des MARIÉS ; il ne parle pas des siens.', 'savoir lesquelles vont avec les vêtements que'), 'D': ('opp', 'He says the job is sometimes STRESSFUL.', 'Il dit que le travail est parfois STRESSANT.', 'c’est parfois stressant')},
  dx=[('A', 'You will hear “comment choisir”. Listen to WHAT: “la décoration”.', 'Vous entendrez « comment choisir ». Écoutez QUOI : « la décoration ».', 'comment choisir la décoration des tables pour un mariage'), ('D', 'You will hear “le travail”. Listen to “parfois…”.', 'Vous entendrez « le travail ». Écoutez « parfois… ».', 'c’est parfois stressant')],
  heard={'B': [('comment faire des bouquets magnifiques', 'how to make magnificent bouquets')], 'E': [('sont plus décontractés pendant la cérémonie et la fête', 'are more relaxed during the ceremony and the party')],
         'A': [('comment choisir la décoration des tables pour un mariage', 'how to choose the table decoration for a wedding')], 'C': [('savoir lesquelles vont avec les vêtements que', 'knowing which ones go with the clothes')], 'D': [('c’est parfois stressant', 'it’s sometimes stressful')]}))
Q.append(TWO(37, {'A': ('Amir est stressé quelquefois.', 'Amir is sometimes stressed.'), 'B': ('Amir trouve facile d’être toujours de bonne humeur.', 'Amir finds it easy to be always in a good mood.'),
  'C': ('Sophie s’est mariée à la mairie l’année dernière.', 'Sophie got married at the town hall last year.'), 'D': ('Un invité au mariage est tombé par terre.', 'A wedding guest fell on the floor.'),
  'E': ('Sophie avait acheté deux gâteaux.', 'Sophie had bought two cakes.')},
  ['c’est parfois stressant', 'Sophie avait pensé à faire l’achat d’un'],
  x={'B': ('opp', 'Staying in a good mood is what he finds HARDEST.', 'Rester de bonne humeur, c’est ce qui est le PLUS DIFFICILE pour lui.', 'c’est de rester de bonne humeur'), 'C': ('opp', 'Sophie ORGANISED a wedding for a couple; she didn’t marry.', 'Sophie a ORGANISÉ un mariage ; elle ne s’est pas mariée.', 'Mon amie Sophie a organisé un mariage'), 'D': ('opp', 'It was the wedding CAKE that fell on the floor.', 'C’est le GÂTEAU qui est tombé par terre.', 'il est tombé par terre')},
  dx=[('B', 'You will hear “de bonne humeur”. Listen to “le plus de mal”.', 'Vous entendrez « de bonne humeur ». Écoutez « le plus de mal ».', 'c’est de rester de bonne humeur'), ('D', 'You will hear “par terre”. Check WHAT fell.', 'Vous entendrez « par terre ». Vérifiez QUOI est tombé.', 'il est tombé par terre')],
  heard={'A': [('c’est parfois stressant', 'it’s sometimes stressful')], 'E': [('Sophie avait pensé à faire l’achat d’un', 'Sophie had thought of buying another')],
         'B': [('c’est de rester de bonne humeur', 'it’s staying in a good mood')], 'C': [('Mon amie Sophie a organisé un mariage', 'my friend Sophie organised a wedding')], 'D': [('il est tombé par terre', 'it fell on the floor')]}))
