# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2021 · Paper 11'; CODE = '0520/11/M/J/21'
CH_LABELS = {'c9': 'Q9–14 Auberge de jeunesse', 'c15': 'Q15–19 Clément à Lyon', 'c20': 'Q20–24 Maryline', 'c25': 'Q25–28 Maryline (2)', 'c29': 'Q29–34 Sylvain', 'c35': 'Q35–37 Camille'}
T1_IDX = 1
Q = []
Q.append(P(1, 'Quel est le numéro de car pour aller à la gare routière ?', 'Which bus number goes to the coach station?', {'A': ('8', '8'), 'B': ('10', '10'), 'C': ('12', '12'), 'D': ('14', '14')},
  'c’est le numéro 14', heard={'D': [('le numéro 14', 'number 14')]}))
Q.append(P(2, 'Où est Karine ?', 'Where is Karine?', {'A': ('dans la salle d’attente', 'in the waiting room'), 'B': ('au café', 'in the café'), 'C': ('au musée', 'in the museum'), 'D': ('à l’arrêt de car', 'at the bus stop')},
  'Je suis dans la salle d’attente', heard={'A': [('la salle d’attente', 'the waiting room')]}))
Q.append(P(3, 'Qui est avec Karine ?', 'Who is with Karine?', {'A': ('sa petite sœur', 'her little sister'), 'B': ('son petit frère', 'her little brother'), 'C': ('sa mère', 'her mother'), 'D': ('son père', 'her father')},
  'Je suis avec ma petite sœur', heard={'A': [('ma petite sœur', 'my little sister')]}))
Q.append(P(4, 'Quelle boisson la mère de Karine vous propose-t-elle ?', 'Which drink does Karine’s mother offer you?', {'A': ('du lait', 'milk'), 'B': ('du café', 'coffee'), 'C': ('de la limonade', 'lemonade'), 'D': ('du chocolat chaud', 'hot chocolate')},
  'de la limonade dans le frigo', heard={'C': [('de la limonade', 'lemonade')]}))
Q.append(P(5, 'Quelle pièce est à côté de votre chambre ?', 'Which room is next to your bedroom?', {'A': ('le bureau', 'the study'), 'B': ('la salle de bains', 'the bathroom'), 'C': ('la salle à manger', 'the dining room'), 'D': ('le salon', 'the living room')},
  'à côté de la salle de bains', heard={'B': [('la salle de bains', 'the bathroom')]}))
Q.append(P(6, 'Où allez-vous demain ?', 'Where are you going tomorrow?', {'A': ('en ville', 'into town'), 'B': ('au parc', 'to the park'), 'C': ('au château', 'to the castle'), 'D': ('au centre commercial', 'to the shopping centre')},
  'aller au centre commercial', heard={'D': [('au centre commercial', 'to the shopping centre')]}))
Q.append(P(7, 'Qu’est-ce que le père de Karine a oublié ?', 'What did Karine’s father forget?', {'A': ('les couteaux', 'the knives'), 'B': ('les fourchettes', 'the forks'), 'C': ('les verres', 'the glasses'), 'D': ('les assiettes', 'the plates')},
  'j’ai oublié de mettre les assiettes', heard={'D': [('les assiettes', 'the plates')]}))
Q.append(P(8, 'Où allez-vous demain soir ?', 'Where are you going tomorrow evening?', {'A': ('à la discothèque', 'to the disco'), 'B': ('au bowling', 'to the bowling alley'), 'C': ('au cirque', 'to the circus'), 'D': ('à un concert', 'to a concert')},
  'nous allons à la discothèque', heard={'A': [('à la discothèque', 'to the disco')]}))
Q.append(P(9, 'L’auberge se trouve :', 'The hostel is located:', {'A': ('dans la forêt', 'in the forest'), 'B': ('au bord d’une rivière', 'beside a river'), 'C': ('près d’un lac', 'near a lake'), 'D': ('à la montagne', 'in the mountains')},
  'au bord d’une rivière', heard={'B': [('au bord d’une rivière', 'beside a river')]}))
Q.append(P(10, 'Activité l’après-midi :', 'Afternoon activity:', {'A': ('la peinture', 'painting'), 'B': ('la guitare', 'guitar'), 'C': ('la pêche', 'fishing'), 'D': ('les échecs', 'chess')},
  'vous pouvez aller à la pêche', heard={'C': [('la pêche', 'fishing')]}))
Q.append(P(11, 'Dans le jardin :', 'In the garden:', {'A': ('un barbecue', 'a barbecue'), 'B': ('un terrain de sport', 'a sports field'), 'C': ('une terrasse avec parasols', 'a terrace with parasols'), 'D': ('des fleurs', 'flowers')},
  'une belle terrasse avec beaucoup de tables et de parasols', heard={'C': [('une belle terrasse', 'a lovely terrace')]}))
Q.append(P(12, 'Au rez-de-chaussée :', 'On the ground floor:', {'A': ('un garage', 'a garage'), 'B': ('une cuisine', 'a kitchen'), 'C': ('une laverie', 'a launderette'), 'D': ('une bibliothèque', 'a library')},
  'une grande cuisine bien équipée', heard={'B': [('une grande cuisine', 'a big kitchen')]}))
Q.append(P(13, 'Chaque chambre a :', 'Each bedroom has:', {'A': ('une télévision', 'a television'), 'B': ('un sèche-cheveux', 'a hairdryer'), 'C': ('des serviettes', 'towels'), 'D': ('un lavabo', 'a washbasin')},
  'des serviettes et une armoire', heard={'C': [('des serviettes', 'towels')]}))
Q.append(P(14, 'Dans le salon :', 'In the lounge:', {'A': ('le wifi', 'wifi'), 'B': ('des magazines', 'magazines'), 'C': ('une cafetière', 'a coffee machine'), 'D': ('des journaux', 'newspapers')},
  'vous connecter à Internet', heard={'A': [('Internet', 'the internet')]}))
LETTER = dict(opts={'A': ('aime faire des achats en ville.', 'likes shopping in town.'), 'B': ('cherche du travail en ce moment.', 'is looking for work at the moment.'), 'C': ('se promène dans le quartier historique.', 'walks in the historic quarter.'),
                    'D': ('trouve la ville trop bruyante.', 'finds the city too noisy.'), 'E': ('préférait son ancienne école.', 'preferred her old school.'), 'F': ('circule en voiture le matin.', 'drives in the morning.')},
  who={'C': 'Clément', 'E': 'Julie', 'A': 'Marine', 'F': 'Le père de Clément', 'B': 'La mère de Clément'},
  other=('someone else', 'quelqu’un d’autre'), all=('the family', 'personne dans la famille'), quote_me=True,
  heard={'C': [('dans le vieux quartier de Lyon', 'in the old quarter of Lyon')], 'E': [('Elle aimait mieux son ancien collège', 'she liked her old school better')], 'A': [('Chaque week-end, elle sort avec elles faire les magasins', 'every weekend she goes out with them shopping')],
         'F': [('il déteste conduire le matin', 'he hates driving in the morning')], 'B': [('elle voudrait trouver un emploi', 'she would like to find a job')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'dans le vieux quartier de Lyon'))
Q.append(LET(16, LETTER['who'], 'Elle aimait mieux son ancien collège'))
Q.append(LET(17, LETTER['who'], 'Chaque week-end, elle sort avec elles faire les magasins'))
Q.append(LET(18, LETTER['who'], 'il déteste conduire le matin'))
Q.append(LET(19, LETTER['who'], 'elle voudrait trouver un emploi'))
# ---- Maryline 1
Q.append(T(20, 'Maryline a quitté la France…', 'Maryline left France…', {'A': ('l’année dernière.', 'last year.'), 'B': ('avec sa grand-mère.', 'with her grandmother.'), 'C': ('au printemps.', 'in the spring.')},
  'Ma famille a quitté la France il y a', x={'B': ('heard', 'The grandmother was ALREADY living in Stockholm; the family went to join her.', 'La grand-mère habitait DÉJÀ à Stockholm ; la famille est partie la rejoindre.', 'pour rejoindre ma grand-mère qui habite ici')},
  dx=[('B', 'You will hear “ma grand-mère”. Listen to “pour rejoindre”.', 'Vous entendrez « ma grand-mère ». Écoutez « pour rejoindre ».', 'pour rejoindre ma grand-mère qui habite ici')],
  heard={'A': [('Ma famille a quitté la France il y a', 'my family left France')], 'B': [('pour rejoindre ma grand-mère qui habite ici', 'to join my grandmother who lives here')]}))
Q.append(T(21, 'À la campagne, qu’est-ce que Maryline apprécie le plus ?', 'In the countryside, what does Maryline like best?', {'A': ('les oiseaux', 'the birds'), 'B': ('les bois', 'the woods'), 'C': ('le calme', 'the peace and quiet')},
  'me promener dans les bois', x={'C': ('heard', 'Sweden is a calm country, but “surtout” (above all) she likes walking in the woods.', 'La Suède est calme, mais « surtout » elle aime se promener dans les bois.', 'c’est un pays calme')},
  dx=[('C', 'You will hear “calme”. Listen to “j’aime surtout…”.', 'Vous entendrez « calme ». Écoutez « j’aime surtout… ».', 'c’est un pays calme')],
  heard={'B': [('me promener dans les bois', 'walk in the woods')], 'C': [('c’est un pays calme', 'it’s a calm country')]}))
Q.append(T(22, 'En été, que fait Maryline avec sa sœur ?', 'In summer, what does Maryline do with her sister?', {'A': ('de la randonnée', 'hiking'), 'B': ('de la natation', 'swimming'), 'C': ('de la voile', 'sailing')},
  'j’aime m’y baigner avec ma sœur', x={'C': ('opp', 'She goes boating with her FATHER, not her sister.', 'Elle fait du bateau avec son PÈRE, pas sa sœur.', 'quelquefois je fais du bateau avec mon père')},
  dx=[('C', 'You will hear “du bateau”. Check WHO with.', 'Vous entendrez « du bateau ». Vérifiez AVEC QUI.', 'quelquefois je fais du bateau avec mon père')],
  heard={'B': [('j’aime m’y baigner avec ma sœur', 'I like swimming there with my sister')], 'C': [('quelquefois je fais du bateau avec mon père', 'sometimes I go boating with my father')]}))
Q.append(T(23, 'En hiver, Maryline fait du…', 'In winter, Maryline does…', {'A': ('patinage.', 'skating.'), 'B': ('foot.', 'football.'), 'C': ('ski.', 'skiing.')},
  'On fait beaucoup de patin à glace sur les lacs', x={'B': ('opp', 'Football is only the COMPARISON with France.', 'Le foot est seulement la COMPARAISON avec la France.', 'un peu comme le foot en France')},
  dx=[('B', 'You will hear “le foot”. Listen to “un peu comme…”.', 'Vous entendrez « le foot ». Écoutez « un peu comme… ».', 'un peu comme le foot en France')],
  heard={'A': [('On fait beaucoup de patin à glace sur les lacs', 'we do a lot of ice-skating on the lakes')], 'B': [('un peu comme le foot en France', 'a bit like football in France')]}))
Q.append(T(24, 'Le week-end, Maryline adore…', 'At the weekend, Maryline loves…', {'A': ('manger au restaurant.', 'eating in a restaurant.'), 'B': ('aller au cinéma.', 'going to the cinema.'), 'C': ('faire du skate.', 'skateboarding.')},
  'c’est faire du skate avec mes amis', x={'A': ('heard', 'After skating they go to a CAFÉ for cakes, not a restaurant.', 'Après le skate, ils vont au CAFÉ manger des gâteaux, pas au restaurant.', 'on va au café manger des gâteaux')},
  dx=[('A', 'You will hear “manger”. Listen to WHERE.', 'Vous entendrez « manger ». Écoutez OÙ.', 'on va au café manger des gâteaux')],
  heard={'C': [('c’est faire du skate avec mes amis', 'it’s skateboarding with my friends')], 'A': [('on va au café manger des gâteaux', 'we go to the café to eat cakes')]}))
# ---- Maryline 2
Q.append(T(25, 'À Stockholm, Maryline a été surprise car, le dimanche, tous les musées…', 'In Stockholm, Maryline was surprised because on Sundays all the museums…', {'A': ('sont gratuits.', 'are free.'), 'B': ('restent ouverts tard.', 'stay open late.'), 'C': ('organisent des spectacles.', 'put on shows.')},
  'le dimanche, les musées ferment tard', x={'A': ('opp', 'Only SOME museums are free.', 'Seulement CERTAINS musées sont gratuits.', 'certains musées sont gratuits')},
  dx=[('A', 'You will hear “gratuits”. Listen to “certains”.', 'Vous entendrez « gratuits ». Écoutez « certains ».', 'certains musées sont gratuits')],
  heard={'B': [('le dimanche, les musées ferment tard', 'on Sundays, the museums close late')], 'A': [('certains musées sont gratuits', 'some museums are free')]}))
Q.append(T(26, 'Maryline pense que les transports en commun à Stockholm sont très…', 'Maryline thinks public transport in Stockholm is very…', {'A': ('chers.', 'expensive.'), 'B': ('propres.', 'clean.'), 'C': ('populaires.', 'popular.')},
  'Les transports en commun sont très utilisés', x={'A': ('opp', 'The metro is “pas cher” (NOT expensive).', 'Le métro est « pas cher » (PAS cher).', 'le métro est pratique et pas cher')},
  dx=[('A', 'You will hear “cher”. Listen to “pas…”.', 'Vous entendrez « cher ». Écoutez « pas… ».', 'le métro est pratique et pas cher')],
  heard={'C': [('Les transports en commun sont très utilisés', 'public transport is used a lot')], 'A': [('le métro est pratique et pas cher', 'the metro is convenient and not expensive')]}))
Q.append(T(27, 'Selon Maryline, à Stockholm on peut facilement…', 'According to Maryline, in Stockholm you can easily…', {'A': ('acheter un vélo.', 'buy a bike.'), 'B': ('faire du tourisme.', 'go sightseeing.'), 'C': ('sortir le soir.', 'go out in the evening.')},
  'il est facile de visiter la ville', x={'A': ('heard', 'Bikes are everywhere, but buying one is never mentioned.', 'Il y a des vélos partout, mais on ne parle pas d’en acheter.', 'les vélos sont partout')},
  dx=[('A', 'You will hear “les vélos”. Is buying mentioned?', 'Vous entendrez « les vélos ». Parle-t-on d’acheter ?', 'les vélos sont partout')],
  heard={'B': [('il est facile de visiter la ville', 'it’s easy to visit the city')], 'A': [('les vélos sont partout', 'bikes are everywhere')]}))
Q.append(T(28, 'Pour éviter la pollution dans la ville de Stockholm, on a…', 'To avoid pollution in Stockholm, they have…', {'A': ('interdit tous les camions.', 'banned all lorries.'), 'B': ('installé un nouveau péage.', 'installed a new toll.'), 'C': ('fermé les parkings.', 'closed the car parks.')},
  'un péage urbain', x={'C': ('opp', 'Car parks were BUILT outside the city, not closed.', 'Des parkings ont été CONSTRUITS hors de la ville, pas fermés.', 'beaucoup de parkings à l’extérieur de la ville')},
  dx=[('C', 'You will hear “les parkings”. Listen to WHERE they are.', 'Vous entendrez « les parkings ». Écoutez OÙ ils sont.', 'beaucoup de parkings à l’extérieur de la ville')],
  heard={'B': [('un péage urbain', 'an urban toll')], 'C': [('beaucoup de parkings à l’extérieur de la ville', 'lots of car parks outside the city')]}))
# ---- Sylvain
Q.append(T(29, 'Où Sylvain a-t-il passé son enfance ?', 'Where did Sylvain spend his childhood?', {'A': ('dans une petite ville', 'in a small town'), 'B': ('près de Paris', 'near Paris'), 'C': ('chez ses grands-parents', 'at his grandparents’'), 'D': ('à la campagne', 'in the countryside')},
  'nature, loin de Paris', x={'B': ('opp', 'FAR from Paris, not near.', 'LOIN de Paris, pas près.', 'nature, loin de Paris'), 'C': ('heard', 'The grandparents only GAVE him animals as presents.', 'Les grands-parents lui OFFRAIENT seulement des animaux.', 'Mes grands-parents m’offraient')},
  dx=[('B', 'You will hear “Paris”. Listen to “loin de…”.', 'Vous entendrez « Paris ». Écoutez « loin de… ».', 'nature, loin de Paris'), ('C', 'You will hear “mes grands-parents”. Listen to the verb.', 'Vous entendrez « mes grands-parents ». Écoutez le verbe.', 'Mes grands-parents m’offraient')],
  heard={'D': [('nature, loin de Paris', 'in nature, far from Paris')], 'C': [('Mes grands-parents m’offraient', 'my grandparents used to give me')]}))
Q.append(T(30, 'Qu’est-ce que Sylvain a décidé de faire pendant son adolescence ?', 'What did Sylvain decide to do during his teens?', {'A': ('Devenir journaliste sportif.', 'Become a sports journalist.'), 'B': ('Faire le tour du monde.', 'Travel round the world.'), 'C': ('Protéger les animaux sauvages.', 'Protect wild animals.'), 'D': ('Devenir joueur de tennis professionnel.', 'Become a professional tennis player.')},
  'j’ai eu l’idée de faire des reportages photographiques sur le sport', x={'C': ('opp', 'Sport took him AWAY from animals.', 'Le sport l’a ÉLOIGNÉ des animaux.', 'ma passion pour le sport m’a éloigné des animaux'), 'D': ('heard', 'He PLAYED a lot of tennis; it did not become his career.', 'Il a BEAUCOUP JOUÉ au tennis ; ce n’est pas devenu son métier.', 'J’ai beaucoup pratiqué le tennis')},
  dx=[('C', 'You will hear “les animaux”. Listen to “m’a éloigné”.', 'Vous entendrez « les animaux ». Écoutez « m’a éloigné ».', 'ma passion pour le sport m’a éloigné des animaux'), ('D', 'You will hear “le tennis”. Was it his job?', 'Vous entendrez « le tennis ». Était-ce son métier ?', 'J’ai beaucoup pratiqué le tennis')],
  heard={'A': [('j’ai eu l’idée de faire des reportages photographiques sur le sport', 'I had the idea of doing photo reports on sport')], 'C': [('ma passion pour le sport m’a éloigné des animaux', 'my passion for sport took me away from animals')], 'D': [('J’ai beaucoup pratiqué le tennis', 'I played a lot of tennis')]}))
Q.append(T(31, 'Que pensait Sylvain après avoir passé cinq ans à Paris ?', 'What did Sylvain think after spending five years in Paris?', {'A': ('Il pensait qu’il était mal payé.', 'He thought he was badly paid.'), 'B': ('Il aimait la variété du travail.', 'He liked the variety of the work.'), 'C': ('Il trouvait sa vie très pénible.', 'He found his life very unpleasant.'), 'D': ('Il trouvait les Parisiens agréables.', 'He found Parisians pleasant.')},
  'avec tous ces gens pressés, ce bruit et cette pollution', x={'D': ('opp', 'He found them in a RUSH: “gens pressés”.', 'Il les trouvait PRESSÉS : « gens pressés ».', 'avec tous ces gens pressés, ce bruit et cette pollution')},
  dx=[('D', 'You will hear “les gens”. Listen to how he describes them.', 'Vous entendrez « les gens ». Écoutez comment il les décrit.', 'avec tous ces gens pressés, ce bruit et cette pollution')],
  heard={'C': [('avec tous ces gens pressés, ce bruit et cette pollution', 'with all those rushed people, that noise and that pollution')]}))
Q.append(T(32, 'Au Kenya, Sylvain a éprouvé un sentiment de…', 'In Kenya, Sylvain felt…', {'A': ('déception.', 'disappointment.'), 'B': ('peur.', 'fear.'), 'C': ('liberté.', 'freedom.'), 'D': ('bonheur.', 'happiness.')},
  'un vrai plaisir', x={'A': ('opp', 'The reality did NOT disappoint him.', 'La réalité NE l’a PAS déçu.', 'ne m’a pas déçu')},
  dx=[('A', 'You will hear “déçu”. Listen to “ne m’a pas…”.', 'Vous entendrez « déçu ». Écoutez « ne m’a pas… ».', 'ne m’a pas déçu')],
  heard={'D': [('un vrai plaisir', 'real pleasure')], 'A': [('ne m’a pas déçu', 'did not disappoint me')]}))
Q.append(T(33, 'Que dit Sylvain à propos de son travail actuel ?', 'What does Sylvain say about his current work?', {'A': ('Il travaille avec un guide.', 'He works with a guide.'), 'B': ('Il fait des recherches pour un livre.', 'He does research for a book.'), 'C': ('Il fait quelques reportages sportifs.', 'He does some sports reports.'), 'D': ('Il commence son travail de bonne heure.', 'He starts work early.')},
  'je pars tôt le matin', x={'A': ('opp', 'He works ALONE.', 'Il travaille SEUL.', 'Je travaille tout seul'), 'C': ('opp', 'He NO LONGER does sports reports.', 'Il NE fait PLUS de reportages sportifs.', 'je ne fais plus de reportages sportifs')},
  dx=[('A', 'You will hear “je travaille”. Listen to “tout seul”.', 'Vous entendrez « je travaille ». Écoutez « tout seul ».', 'Je travaille tout seul'), ('C', 'You will hear “reportages sportifs”. Listen to “ne… plus”.', 'Vous entendrez « reportages sportifs ». Écoutez « ne… plus ».', 'je ne fais plus de reportages sportifs')],
  heard={'D': [('je pars tôt le matin', 'I leave early in the morning')], 'A': [('Je travaille tout seul', 'I work all alone')], 'C': [('je ne fais plus de reportages sportifs', 'I no longer do sports reports')]}))
Q.append(T(34, 'Pourquoi est-ce que les jeunes écrivent à Sylvain ?', 'Why do young people write to Sylvain?', {'A': ('Ils lui demandent surtout des conseils.', 'They mainly ask him for advice.'), 'B': ('Ils partagent ses inquiétudes.', 'They share his worries.'), 'C': ('Ils veulent être photographes comme lui.', 'They want to be photographers like him.'), 'D': ('Ils aimeraient aussi devenir riches.', 'They would also like to become rich.')},
  'ils s’inquiètent, comme moi, pour l’avenir de notre monde', x={'A': ('opp', 'They write to tell him THEIR IDEAS, not to ask advice.', 'Ils lui écrivent pour lui parler de LEURS IDÉES, pas pour demander des conseils.', 'me parler de leurs idées'), 'D': ('opp', 'Sylvain himself is NOT rich.', 'Sylvain lui-même N’est PAS riche.', 'je ne suis pas riche')},
  dx=[('A', 'You will hear “m’écrivent”. Listen to WHAT they write about.', 'Vous entendrez « m’écrivent ». Écoutez DE QUOI ils parlent.', 'me parler de leurs idées'), ('D', 'You will hear “riche”. Listen to “je ne suis pas…”.', 'Vous entendrez « riche ». Écoutez « je ne suis pas… ».', 'je ne suis pas riche')],
  heard={'B': [('ils s’inquiètent, comme moi, pour l’avenir de notre monde', 'they worry, like me, about the future of our world')], 'A': [('me parler de leurs idées', 'tell me about their ideas')], 'D': [('je ne suis pas riche', 'I’m not rich')]}))
# ---- Camille
Q.append(TWO(35, {'A': ('Camille s’entraîne tous les jours.', 'Camille trains every day.'), 'B': ('Chaque week-end, Camille participe à des compétitions.', 'Every weekend, Camille takes part in competitions.'),
  'C': ('Cette année, Camille a trouvé sa routine fatigante.', 'This year, Camille has found her routine tiring.'), 'D': ('Camille organise bien son travail scolaire et ses entraînements.', 'Camille organises her schoolwork and training well.'),
  'E': ('Camille veut gagner sa vie en faisant du sport.', 'Camille wants to earn her living through sport.')},
  ['cette année j’ai trouvé ça épuisant', 'c’est une question d’équilibre'],
  x={'A': ('opp', 'She trains THREE evenings a week.', 'Elle s’entraîne TROIS soirs par semaine.', 'Je m’entraîne trois soirs par semaine'), 'B': ('opp', 'She leaves ONE weekend in TWO.', 'Elle part UN week-end sur DEUX.', 'un week-end sur deux'), 'E': ('opp', 'She will NOT make a living from sport.', 'Elle NE vivra PAS du sport.', 'ne vivrai pas de sport')},
  dx=[('A', 'You will hear “m’entraîne”. Listen to the number of evenings.', 'Vous entendrez « m’entraîne ». Écoutez le nombre de soirs.', 'Je m’entraîne trois soirs par semaine'), ('E', 'You will hear “du sport”. Listen to “ne vivrai pas de…”.', 'Vous entendrez « du sport ». Écoutez « ne vivrai pas de… ».', 'ne vivrai pas de sport')],
  heard={'C': [('cette année j’ai trouvé ça épuisant', 'this year I found it exhausting')], 'D': [('c’est une question d’équilibre', 'it’s a question of balance')],
         'A': [('Je m’entraîne trois soirs par semaine', 'I train three evenings a week')], 'B': [('un week-end sur deux', 'one weekend in two')], 'E': [('ne vivrai pas de sport', 'will not live off sport')]}))
Q.append(TWO(36, {'A': ('Camille a été sélectionnée pour les championnats de France.', 'Camille was selected for the French championships.'), 'B': ('En avril, Camille a perdu une compétition.', 'In April, Camille lost a competition.'),
  'C': ('Camille aimerait sortir plus souvent avec ses copains.', 'Camille would like to go out more often with her friends.'), 'D': ('L’année dernière, Camille s’est fait mal au bras.', 'Last year, Camille hurt her arm.'),
  'E': ('Quand elle ne fait pas de sport, Camille se fâche.', 'When she does not do sport, Camille gets angry.')},
  ['je n’ai pas réussi aux', 'je me mets facilement en colère'],
  x={'A': ('opp', 'She was selected for the EUROPEAN championships.', 'Elle a été sélectionnée pour les championnats d’EUROPE.', 'On était 20 Françaises sélectionnées pour les championnats d’Europe'), 'C': ('opp', 'She does NOT feel she misses outings.', 'Elle N’a PAS l’impression de manquer des sorties.', 'Je n’ai pas l’impression de manquer des'), 'D': ('opp', 'The injury was to her LEG.', 'La blessure était à la JAMBE.', 'une blessure à la jambe')},
  dx=[('A', 'You will hear “les championnats”. Listen to WHICH ones.', 'Vous entendrez « les championnats ». Écoutez LESQUELS.', 'On était 20 Françaises sélectionnées pour les championnats d’Europe'), ('D', 'You will hear “une blessure”. Listen to WHERE.', 'Vous entendrez « une blessure ». Écoutez OÙ.', 'une blessure à la jambe')],
  heard={'B': [('je n’ai pas réussi aux', 'I did not succeed at the')], 'E': [('je me mets facilement en colère', 'I easily get angry')],
         'A': [('On était 20 Françaises sélectionnées pour les championnats d’Europe', 'there were 20 Frenchwomen selected for the European championships')], 'C': [('Je n’ai pas l’impression de manquer des', 'I don’t feel I’m missing')], 'D': [('une blessure à la jambe', 'a leg injury')]}))
Q.append(TWO(37, {'A': ('Dans le passé, Camille était plus patiente.', 'In the past, Camille was more patient.'), 'B': ('Maintenant, Camille peut mieux se concentrer en classe.', 'Now, Camille can concentrate better in class.'),
  'C': ('À l’école, Camille veut être la meilleure de sa classe.', 'At school, Camille wants to be the best in her class.'), 'D': ('Pour Camille, l’essentiel est de gagner ses compétitions sportives.', 'For Camille, the main thing is to win her sports competitions.'),
  'E': ('Quand Camille perd, elle devient plus motivée.', 'When Camille loses, she becomes more motivated.')},
  ['je suis maintenant capable de me concentrer pendant des heures', 'Ça me motive'],
  x={'A': ('opp', 'She has MORE patience NOW than in the past.', 'Elle a PLUS de patience MAINTENANT que dans le passé.', 'j’ai plus de patience que dans le passé'), 'C': ('opp', 'Her goal in class is NOT to be first.', 'Son but en classe N’est PAS d’être la première.', 'ce n’est pas d’être la première'), 'D': ('opp', 'What matters most is to know she did her BEST.', 'Ce qui compte le plus, c’est d’avoir fait de son MIEUX.', 'ce qui compte le plus pour moi, c’est de savoir que j’ai fait de mon')},
  dx=[('A', 'You will hear “patience”. Listen to “que dans le passé”.', 'Vous entendrez « patience ». Écoutez « que dans le passé ».', 'j’ai plus de patience que dans le passé'), ('D', 'You will hear “gagner”. Listen to “ce qui compte le plus”.', 'Vous entendrez « gagner ». Écoutez « ce qui compte le plus ».', 'ce qui compte le plus pour moi, c’est de savoir que j’ai fait de mon')],
  heard={'B': [('je suis maintenant capable de me concentrer pendant des heures', 'I am now able to concentrate for hours')], 'E': [('Ça me motive', 'it motivates me')],
         'A': [('j’ai plus de patience que dans le passé', 'I have more patience than in the past')], 'C': [('ce n’est pas d’être la première', 'it’s not to be the first')], 'D': [('ce qui compte le plus pour moi, c’est de savoir que j’ai fait de mon', 'what matters most to me is knowing I did my')]}))
