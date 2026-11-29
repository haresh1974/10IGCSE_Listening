# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2025 · Paper 13'; CODE = '0520/13/M/J/25'
CH_LABELS = {'c9': 'Q9–14 ProLivres', 'c15': 'Q15–19 Sports nautiques', 'c20': 'Q20–24 Arthur', 'c25': 'Q25–28 Sylvain', 'c29': 'Q29–34 Joanne', 'c35': 'Q35–37 Pierre'}
Q = []
Q.append(P(1, 'Comment allez-vous au centre-ville ?', 'How do you get to the town centre?', {'A': ('le bus', 'bus'), 'B': ('le vélo', 'bike'), 'C': ('le métro', 'metro'), 'D': ('la voiture', 'car')},
  'On va au centre-ville en métro', heard={'C': [('en métro', 'by metro')]}))
Q.append(P(2, 'Où est-ce que Patrick veut aller ?', 'Where does Patrick want to go?', {'A': ('le zoo', 'zoo'), 'B': ('le stade', 'stadium'), 'C': ('le musée', 'museum'), 'D': ('la piscine', 'swimming pool')},
  'Allons visiter le musée', heard={'C': [('visiter le musée', 'visit the museum')]}))
Q.append(P(3, 'Qu’est-ce que Patrick vous propose de manger ?', 'What does Patrick suggest you eat?', {'A': ('la pizza', 'pizza'), 'B': ('les pâtes', 'pasta'), 'C': ('le hamburger', 'burger'), 'D': ('la glace', 'ice cream')},
  'Tu veux manger des pâtes', heard={'B': [('des pâtes', 'pasta')]}))
Q.append(P(4, 'Que fait Lucas dans la vie ?', 'What does Lucas do for a living?', {'A': ('footballeur', 'footballer'), 'B': ('chauffeur', 'driver'), 'C': ('cuisinier', 'cook'), 'D': ('policier', 'police officer')},
  'Il est footballeur professionnel', heard={'A': [('footballeur professionnel', 'professional footballer')]}))
Q.append(P(5, 'Qu’est-ce que Lucas veut acheter ?', 'What does Lucas want to buy?', {'A': ('la chemise', 'shirt'), 'B': ('les chaussures', 'shoes'), 'C': ('le pantalon', 'trousers'), 'D': ('la veste', 'jacket')},
  'acheter de nouvelles chaussures', heard={'B': [('de nouvelles chaussures', 'new shoes')]}))
Q.append(P(6, 'Qu’est-ce que Patrick vous montre ?', 'What does Patrick show you?', {'A': ('la cathédrale', 'cathedral'), 'B': ('l’arbre', 'tree'), 'C': ('le château', 'castle'), 'D': ('le pont', 'bridge')},
  'Regarde ce pont', heard={'D': [('ce pont', 'this bridge')]}))
Q.append(P(7, 'Qu’est-ce que Patrick vous donne ?', 'What does Patrick give you?', {'A': ('la pomme', 'apple'), 'B': ('le portable', 'mobile phone'), 'C': ('le parapluie', 'umbrella'), 'D': ('le bonbon', 'sweet')},
  'Prends mon parapluie', heard={'C': [('mon parapluie', 'my umbrella')]}))
Q.append(P(8, 'Qu’allez-vous faire ce soir ?', 'What are you going to do this evening?', {'A': ('danser', 'dance'), 'B': ('jouer aux échecs', 'play chess'), 'C': ('écouter de la musique', 'listen to music'), 'D': ('regarder la télévision', 'watch television')},
  'on va regarder la télévision', heard={'D': [('regarder la télévision', 'watch television')]}))
Q.append(P(9, 'Ouverture du magasin à :', 'The shop opens at:', {'A': ('8:30', '8:30'), 'B': ('9:30', '9:30'), 'C': ('10:30', '10:30'), 'D': ('11:30', '11:30')},
  'à partir de 10 heures 30', heard={'C': [('à partir de 10 heures 30', 'from 10:30')]}))
Q.append(P(10, 'À côté du salon de thé, il y a :', 'Next to the tea room, there is:', {'A': ('l’ascenseur', 'the lift'), 'B': ('les toilettes', 'the toilets'), 'C': ('l’escalier', 'the stairs'), 'D': ('la caisse', 'the till')},
  'à côté de l’ascenseur', heard={'A': [('à côté de l’ascenseur', 'next to the lift')]}))
Q.append(P(11, 'Cette semaine, un musicien va jouer :', 'This week, a musician will play:', {'A': ('de la batterie', 'drums'), 'B': ('du piano', 'piano'), 'C': ('de la guitare', 'guitar'), 'D': ('du violon', 'violin')},
  'jouera du violon', heard={'D': [('jouera du violon', 'will play the violin')]}))
Q.append(P(12, 'Exposition de peintures sur :', 'Painting exhibition on:', {'A': ('la plaine', 'plains'), 'B': ('la forêt', 'forest'), 'C': ('la rivière', 'river'), 'D': ('la montagne', 'mountains')},
  'les magnifiques paysages de forêt', heard={'B': [('paysages de forêt', 'forest landscapes')]}))
Q.append(P(13, 'Livres en promotion :', 'Books on promotion:', {'A': ('les romans policiers', 'detective novels'), 'B': ('les livres de jardinage', 'gardening books'), 'C': ('les livres pour enfants', 'children’s books'), 'D': ('les livres de cuisine', 'cookery books')},
  'toute la collection de livres pour enfants', heard={'C': [('livres pour enfants', 'children’s books')]}))
Q.append(P(14, 'Fermeture exceptionnelle :', 'Exceptional closure:', {'A': ('lundi', 'Monday'), 'B': ('mardi', 'Tuesday'), 'C': ('mercredi', 'Wednesday'), 'D': ('jeudi', 'Thursday')},
  'fermé exceptionnellement ce lundi', heard={'A': [('ce lundi', 'this Monday')]}))
LETTER = dict(opts={'A': ('C’est un sport qui aide à rester sain.', 'It is a sport that helps you stay healthy.'), 'B': ('C’est un sport qui coûte cher.', 'It is an expensive sport.'),
                    'C': ('Raoul pratiquait ce sport quand il était petit.', 'Raoul did this sport when he was little.'), 'D': ('Raoul est passionné par ce sport.', 'Raoul is passionate about this sport.'),
                    'E': ('Raoul pense que ce sport est démodé.', 'Raoul thinks this sport is old-fashioned.'), 'F': ('Raoul déteste ce sport.', 'Raoul hates this sport.')},
  who={'E': 'ski nautique', 'C': 'voile', 'F': 'plongée', 'A': 'natation', 'D': 'surf'},
  other=('another sport', 'un autre sport'), all=('the sports', 'aucun des sports'), quote_me=True,
  heard={'E': [('ce n’est plus tellement à la mode', 'it is not really fashionable any more')], 'C': [('j’en faisais souvent quand j’étais plus jeune', 'I used to do it often when I was younger')],
         'F': [('j’ai horreur de ça', 'I hate it')], 'A': [('C’est bon pour la santé', 'it is good for your health')], 'D': [('c’est passionnant', 'it is exciting')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'ce n’est plus tellement à la mode'))
Q.append(LET(16, LETTER['who'], 'j’en faisais souvent quand j’étais plus jeune'))
Q.append(LET(17, LETTER['who'], 'j’ai horreur de ça'))
Q.append(LET(18, LETTER['who'], 'C’est bon pour la santé'))
Q.append(LET(19, LETTER['who'], 'c’est passionnant'))
# ---- Arthur
Q.append(T(20, 'Arthur fait son stage à l’agence immobilière…', 'Arthur is doing his work experience at the estate agency…', {'A': ('avec un copain.', 'with a friend.'), 'B': ('depuis quelques jours.', 'for a few days.'), 'C': ('pendant ses vacances.', 'during his holidays.')},
  'Un ami qui est employé dans cette entreprise', x={'B': ('opp', 'He started a few MONTHS ago, not days.', 'Il a commencé il y a quelques MOIS, pas quelques jours.', 'J’ai commencé il y a quelques mois')},
  dx=[('B', 'You will hear “il y a quelques…”. Listen to the time word that follows.', 'Vous entendrez « il y a quelques… ». Écoutez le mot de temps qui suit.', 'J’ai commencé il y a quelques mois')],
  heard={'A': [('Un ami qui est employé dans cette entreprise', 'a friend who works at this company')], 'B': [('J’ai commencé il y a quelques mois', 'I started a few months ago')]}))
Q.append(T(21, 'Arthur aide sa cheffe à vendre des…', 'Arthur helps his boss sell…', {'A': ('bâtiments commerciaux.', 'commercial buildings.'), 'B': ('appartements modernes.', 'modern flats.'), 'C': ('maisons magnifiques.', 'magnificent houses.')},
  'des maisons de luxe splendides', x={'B': ('heard', 'New flats are mentioned, but they are NOT his responsibility.', 'Les appartements neufs sont mentionnés, mais ils ne sont PAS sa responsabilité.', 'des appartements neufs dans des immeubles contemporains')},
  dx=[('B', 'You will hear “des appartements neufs”. Listen to what he says next.', 'Vous entendrez « des appartements neufs ». Écoutez la suite.', 'des appartements neufs dans des immeubles contemporains')],
  heard={'C': [('des maisons de luxe splendides', 'splendid luxury houses')], 'B': [('des appartements neufs dans des immeubles contemporains', 'new flats in contemporary buildings')]}))
Q.append(T(22, 'Les clients d’Arthur sont souvent des…', 'Arthur’s clients are often…', {'A': ('couples mariés.', 'married couples.'), 'B': ('personnes âgées.', 'elderly people.'), 'C': ('gens célèbres.', 'famous people.')},
  'jeunes professionnels mariés', x={'B': ('opp', 'Very elderly clients are RARE.', 'Les clients très âgés sont RARES.', 'les clients très âgés sont rares')},
  dx=[('B', 'You will hear “très âgés”. Listen to how often they come.', 'Vous entendrez « très âgés ». Écoutez à quelle fréquence ils viennent.', 'les clients très âgés sont rares')],
  heard={'A': [('jeunes professionnels mariés', 'young married professionals')], 'B': [('les clients très âgés sont rares', 'very elderly clients are rare')]}))
Q.append(T(23, 'Arthur aime ce métier parce qu’il…', 'Arthur likes this job because he…', {'A': ('gagne plus le week-end.', 'earns more at the weekend.'), 'B': ('découvre de nouveaux quartiers.', 'discovers new areas.'), 'C': ('peut pratiquer son anglais.', 'can practise his English.')},
  'J’ai découvert plein d’endroits en ville', x={'A': ('heard', 'He WORKS late and at weekends; nothing is said about earning more.', 'Il TRAVAILLE tard et le week-end ; rien sur un meilleur salaire.', 'travailler tard le soir et le week-end')},
  dx=[('A', 'You will hear “le week-end”. Check what he says about it.', 'Vous entendrez « le week-end ». Vérifiez ce qu’il en dit.', 'travailler tard le soir et le week-end')],
  heard={'B': [('J’ai découvert plein d’endroits en ville', 'I have discovered lots of places in town')], 'A': [('travailler tard le soir et le week-end', 'work late in the evening and at the weekend')]}))
Q.append(T(24, 'Plus tard, Arthur voudrait…', 'Later, Arthur would like to…', {'A': ('vivre à la montagne.', 'live in the mountains.'), 'B': ('voyager sur un bateau.', 'travel on a boat.'), 'C': ('écrire un roman d’aventure.', 'write an adventure novel.')},
  'je dois acheter un voilier', x={},
  dx=[(None, 'You will hear a word for a type of boat. Listen to “acheter un…”.', 'Vous entendrez un mot pour un type de bateau. Écoutez « acheter un… ».', 'je dois acheter un voilier')],
  heard={'B': [('acheter un voilier', 'buy a sailing boat')]}))
# ---- Sylvain
Q.append(T(25, 'Pendant son stage, Sylvain doit…', 'During his placement, Sylvain has to…', {'A': ('accueillir les clients.', 'welcome clients.'), 'B': ('répondre au téléphone.', 'answer the phone.'), 'C': ('bien organiser son temps.', 'organise his time well.')},
  'je reçois les clients à la réception', x={'C': ('heard', 'He organises the AGENTS’ schedules, not his own time.', 'Il organise les emplois du temps des AGENTS, pas son propre temps.', 'les emplois du temps des agents')},
  dx=[('C', 'You will hear “les emplois du temps”. Check whose schedules.', 'Vous entendrez « les emplois du temps ». Vérifiez ceux de qui.', 'les emplois du temps des agents')],
  heard={'A': [('je reçois les clients à la réception', 'I receive clients at reception')], 'C': [('les emplois du temps des agents', 'the agents’ timetables')]}))
Q.append(T(26, 'Tous les jours, Sylvain…', 'Every day, Sylvain…', {'A': ('imprime des brochures publicitaires.', 'prints advertising brochures.'), 'B': ('trouve des solutions aux problèmes urgents.', 'finds solutions to urgent problems.'), 'C': ('assiste aux réunions avec le personnel.', 'attends meetings with the staff.')},
  'J’accompagne le patron quand il se réunit chaque matin', x={'B': ('heard', 'It is the BOSS who deals with urgent problems.', 'C’est LE PATRON qui s’occupe des problèmes urgents.', 'il doit s’occuper de problèmes urgents')},
  dx=[('B', 'You will hear “problèmes urgents”. Check WHO deals with them.', 'Vous entendrez « problèmes urgents ». Vérifiez QUI s’en occupe.', 'il doit s’occuper de problèmes urgents')],
  heard={'C': [('J’accompagne le patron quand il se réunit chaque matin', 'I go with the boss when he meets the whole team each morning')], 'B': [('il doit s’occuper de problèmes urgents', 'he has to deal with urgent problems')]}))
Q.append(T(27, 'Selon Sylvain, les employés de l’agence sont…', 'According to Sylvain, the agency’s employees are…', {'A': ('énergiques.', 'energetic.'), 'B': ('stressés.', 'stressed.'), 'C': ('sérieux.', 'serious.')},
  'les agents sont dynamiques', x={'B': ('opp', 'The atmosphere is NOT too stressful.', 'L’ambiance n’est PAS trop stressante.', 'n’est pas trop stressante')},
  dx=[('B', 'You will hear “stressante”. Listen for “pas”.', 'Vous entendrez « stressante ». Écoutez le « pas ».', 'n’est pas trop stressante')],
  heard={'A': [('les agents sont dynamiques', 'the agents are dynamic')], 'B': [('n’est pas trop stressante', 'is not too stressful')]}))
Q.append(T(28, 'Dans l’avenir, Sylvain voudrait…', 'In the future, Sylvain would like to…', {'A': ('travailler avec ses mains.', 'work with his hands.'), 'B': ('devenir informaticien.', 'become a computer scientist.'), 'C': ('créer sa propre entreprise.', 'set up his own business.')},
  'les métiers manuels', heard={'A': [('les métiers manuels', 'manual jobs')]}))
# ---- Joanne
Q.append(T(29, 'Joanne aime surtout…', 'What Joanne likes most is…', {'A': ('donner des cours en salle de gym.', 'giving classes in a gym.'), 'B': ('aller courir en plein air.', 'going running outdoors.'), 'C': ('poster ses vidéos en ligne.', 'posting her videos online.'), 'D': ('aider les gens à s’entraîner régulièrement.', 'helping people train regularly.')},
  'suivre un entraînement régulier', x={'A': ('opp', 'She USED to travel between gyms and lost time; now her classes are online.', 'Elle se DÉPLAÇAIT entre des salles de gym et perdait du temps ; maintenant ses cours sont en ligne.', 'je me déplaçais beaucoup entre plusieurs salles de gym')},
  dx=[('A', 'You will hear “salles de gym”. Listen to the tense: “Avant…”.', 'Vous entendrez « salles de gym ». Écoutez le temps : « Avant… ».', 'je me déplaçais beaucoup entre plusieurs salles de gym')],
  heard={'D': [('suivre un entraînement régulier', 'follow regular training')], 'A': [('je me déplaçais beaucoup entre plusieurs salles de gym', 'I used to travel a lot between several gyms')]}))
Q.append(T(30, 'Dans le passé, Joanne trouvait les réseaux sociaux…', 'In the past, Joanne found social media…', {'A': ('plutôt ennuyeux.', 'rather boring.'), 'B': ('vraiment nécessaires.', 'really necessary.'), 'C': ('trop dangereux.', 'too dangerous.'), 'D': ('très utiles.', 'very useful.')},
  'ils présentaient trop de dangers', x={'B': ('opp', 'That is what she thinks TODAY, not in the past.', 'C’est ce qu’elle pense AUJOURD’HUI, pas dans le passé.', 'Mais aujourd’hui'), 'D': ('opp', 'That is what she thinks TODAY, not in the past.', 'C’est ce qu’elle pense AUJOURD’HUI, pas dans le passé.', 'extrêmement utiles')},
  dx=[('D', 'You will hear “utiles”. Listen to “Mais aujourd’hui”: which time is she talking about?', 'Vous entendrez « utiles ». Écoutez « Mais aujourd’hui » : de quelle époque parle-t-elle ?', 'extrêmement utiles')],
  heard={'C': [('ils présentaient trop de dangers', 'they presented too many dangers')], 'D': [('extrêmement utiles', 'extremely useful')]}))
Q.append(T(31, 'Dans sa vidéo la plus populaire, Joanne rappelle l’importance…', 'In her most popular video, Joanne reminds us of the importance of…', {'A': ('d’une bonne alimentation.', 'a good diet.'), 'B': ('des exercices de relaxation.', 'relaxation exercises.'), 'C': ('d’un comportement positif.', 'positive behaviour.'), 'D': ('du repos entre les entraînements.', 'rest between workouts.')},
  'rôle important d’une alimentation équilibrée', x={'D': ('opp', 'Rest is the topic of her NEXT video, not the most popular one.', 'Le repos est le sujet de sa PROCHAINE vidéo, pas de la plus regardée.', 'prochain sujet sera le besoin de se reposer')},
  dx=[('D', 'You will hear about rest. Listen to “Mon prochain sujet…”.', 'Vous entendrez parler du repos. Écoutez « Mon prochain sujet… ».', 'prochain sujet sera le besoin de se reposer')],
  heard={'A': [('une alimentation équilibrée', 'a balanced diet')], 'D': [('prochain sujet sera le besoin de se reposer', 'next subject will be the need to rest')]}))
Q.append(T(32, 'Joanne a…', 'Joanne…', {'A': ('été avocate pendant cinq ans.', 'was a lawyer for five years.'), 'B': ('commencé le CrossFit au lycée.', 'started CrossFit at school.'), 'C': ('été championne de boxe.', 'was a boxing champion.'), 'D': ('étudié à l’étranger.', 'studied abroad.')},
  'je suis allée à l’université en Californie', x={'A': ('opp', 'She was a lawyer for THREE years.', 'Elle a été avocate pendant TROIS ans.', 'travaillé pendant trois ans comme avocate'), 'B': ('opp', 'She discovered CrossFit at UNIVERSITY.', 'Elle a découvert le CrossFit à L’UNIVERSITÉ.', 'j’ai découvert un sport intensif qui s’appelle le CrossFit')},
  dx=[('A', 'You will hear “avocate”. Listen to the number of years.', 'Vous entendrez « avocate ». Écoutez le nombre d’années.', 'travaillé pendant trois ans comme avocate'), ('B', 'You will hear “CrossFit”. Listen to where she discovered it: “Là-bas”.', 'Vous entendrez « CrossFit ». Écoutez où elle l’a découvert : « Là-bas ».', 'j’ai découvert un sport intensif qui s’appelle le CrossFit')],
  heard={'D': [('je suis allée à l’université en Californie', 'I went to university in California')], 'A': [('travaillé pendant trois ans comme avocate', 'worked for three years as a lawyer')], 'B': [('le CrossFit', 'CrossFit')]}))
Q.append(T(33, 'Quand Joanne a changé de métier, elle a dû…', 'When Joanne changed jobs, she had to…', {'A': ('développer sa confiance en elle.', 'build up her self-confidence.'), 'B': ('habiter avec sa sœur aînée.', 'live with her older sister.'), 'C': ('emprunter de l’argent à ses parents.', 'borrow money from her parents.'), 'D': ('faire une formation de premiers secours.', 'do a first-aid course.')},
  'obligée de dormir chez ma grande', x={'A': ('opp', 'She ALWAYS had confidence in herself.', 'Elle a TOUJOURS eu confiance en elle.', 'j’ai toujours eu confiance en moi')},
  dx=[('A', 'You will hear “confiance en moi”. Listen to the word before it: “toujours”.', 'Vous entendrez « confiance en moi ». Écoutez le mot avant : « toujours ».', 'j’ai toujours eu confiance en moi')],
  heard={'B': [('obligée de dormir chez ma grande', 'forced to sleep at my big sister’s')], 'A': [('j’ai toujours eu confiance en moi', 'I always had confidence in myself')]}))
Q.append(T(34, 'D’après Joanne, les jeunes devraient…', 'According to Joanne, young people should…', {'A': ('être plus patients.', 'be more patient.'), 'B': ('s’amuser autant que possible.', 'have as much fun as possible.'), 'C': ('poursuivre leur rêve.', 'follow their dream.'), 'D': ('faire des choix courageux.', 'make brave choices.')},
  'de suivre leur passion', x={'B': ('opp', 'They must NOT think only about having fun.', 'Ils ne doivent PAS penser qu’à s’amuser.', 'ne pas penser qu’à s’amuser'), 'D': ('heard', 'She says it takes a lot of courage, but the advice is to follow their passion.', 'Elle dit qu’il faut du courage, mais le conseil est de suivre leur passion.', 'il faut beaucoup de courage')},
  dx=[('B', 'You will hear “s’amuser”. Listen for “ne pas”.', 'Vous entendrez « s’amuser ». Écoutez « ne pas ».', 'ne pas penser qu’à s’amuser')],
  heard={'C': [('de suivre leur passion', 'to follow their passion')], 'B': [('ne pas penser qu’à s’amuser', 'not to think only about having fun')], 'D': [('il faut beaucoup de courage', 'it takes a lot of courage')]}))
# ---- Pierre (choose TWO)
Q.append(TWO(35, {'A': ('Pierre trouve qu’il y a trop d’habitants en Nouvelle-Calédonie.', 'Pierre thinks there are too many people in New Caledonia.'), 'B': ('En grandissant, Pierre a visité de nombreux pays.', 'Growing up, Pierre visited many countries.'),
  'C': ('Selon Pierre, la nature est merveilleuse en Nouvelle-Calédonie.', 'According to Pierre, nature is wonderful in New Caledonia.'), 'D': ('Pierre habite en Nouvelle-Calédonie depuis la fin de ses études.', 'Pierre has lived in New Caledonia since finishing his studies.'),
  'E': ('Pierre a toujours voulu devenir océanologue.', 'Pierre always wanted to become an oceanographer.')},
  ['la beauté des espaces naturels et de l’océan', 'j’ai décidé de m’installer à Nouméa'],
  x={'A': ('opp', 'It is PARIS that is crowded, not New Caledonia.', 'C’est PARIS où il y a beaucoup de monde, pas la Nouvelle-Calédonie.', 'une capitale où il y a énormément de monde'), 'B': ('opp', 'He had NEVER travelled until he was 21.', 'Il n’avait JAMAIS voyagé avant 21 ans.', 'je n’avais jamais voyagé'), 'E': ('opp', 'It was NOT a job he thought of as a child.', 'Ce n’était PAS un métier auquel il pensait enfant.', 'Ce n’était pas un métier auquel je pensais')},
  dx=[('A', 'You will hear “énormément de monde”. Check WHICH place he is talking about.', 'Vous entendrez « énormément de monde ». Vérifiez DE QUEL endroit il parle.', 'une capitale où il y a énormément de monde'), ('E', 'You will hear “océanologue”. Listen for “Ce n’était pas…”.', 'Vous entendrez « océanologue ». Écoutez « Ce n’était pas… ».', 'Ce n’était pas un métier auquel je pensais')],
  heard={'C': [('la beauté des espaces naturels et de l’océan', 'the beauty of the natural spaces and the ocean')], 'D': [('j’ai décidé de m’installer à Nouméa', 'I decided to settle in Nouméa')],
         'A': [('une capitale où il y a énormément de monde', 'a capital with an enormous number of people')], 'B': [('je n’avais jamais voyagé', 'I had never travelled')], 'E': [('Ce n’était pas un métier auquel je pensais', 'it was not a job I thought of')]}))
Q.append(TWO(36, {'A': ('Pierre passe la plus grosse partie de son temps au laboratoire.', 'Pierre spends most of his time in the laboratory.'), 'B': ('Pierre est fasciné par la vie sous-marine.', 'Pierre is fascinated by underwater life.'),
  'C': ('D’après Pierre, le nombre de touristes a baissé en 15 ans.', 'According to Pierre, the number of tourists has fallen in 15 years.'), 'D': ('Selon Pierre, l’océan est menacé par le réchauffement climatique.', 'According to Pierre, the ocean is threatened by global warming.'),
  'E': ('Pierre est particulièrement préoccupé par la pollution.', 'Pierre is particularly worried about pollution.')},
  ['j’adore observer les espèces marines', 'Ce qui m’inquiète vraiment'],
  x={'A': ('heard', 'He works in the lab in the MORNING and at sea in the afternoon.', 'Il travaille au laboratoire LE MATIN et en mer l’après-midi.', 'Le matin, je travaille au laboratoire'), 'C': ('opp', 'Tourism has DEVELOPED a lot.', 'Le tourisme s’est beaucoup DÉVELOPPÉ.', 'le tourisme s’est beaucoup')},
  dx=[('A', 'You will hear “laboratoire”. Listen to “Le matin…” and what he does in the afternoon.', 'Vous entendrez « laboratoire ». Écoutez « Le matin… » et l’après-midi.', 'Le matin, je travaille au laboratoire'), ('C', 'You will hear “le tourisme”. Listen to the verb that follows.', 'Vous entendrez « le tourisme ». Écoutez le verbe qui suit.', 'le tourisme s’est beaucoup')],
  heard={'B': [('j’adore observer les espèces marines', 'I love observing marine species')], 'E': [('Ce qui m’inquiète vraiment', 'what really worries me')],
         'A': [('Le matin, je travaille au laboratoire', 'in the morning I work in the laboratory')], 'C': [('le tourisme s’est beaucoup', 'tourism has greatly')]}))
Q.append(TWO(37, {'A': ('Pierre manque parfois des événements familiaux.', 'Pierre sometimes misses family events.'), 'B': ('Pierre ira à une conférence en Bretagne l’an prochain.', 'Pierre will go to a conference in Brittany next year.'),
  'C': ('Pierre pense que sa vie est extraordinaire.', 'Pierre thinks his life is extraordinary.'), 'D': ('Pendant son temps libre, Pierre choisit de rester chez lui.', 'In his free time, Pierre chooses to stay at home.'),
  'E': ('Pierre utilise son télescope pour observer les étoiles.', 'Pierre uses his telescope to watch the stars.')},
  ['de rater le mariage de ma sœur', 'à cuisiner et à lire seul chez moi'],
  x={'B': ('opp', 'The conference is NEXT MONTH, not next year.', 'La conférence est LE MOIS PROCHAIN, pas l’an prochain.', 'le mois prochain'), 'C': ('opp', 'Only SOME aspects of his life are unusual.', 'Seuls CERTAINS aspects de sa vie sont peu ordinaires.', 'certains aspects de ma vie sont peu ordinaires'), 'E': ('opp', 'He is GOING to buy a telescope: he does not have one yet.', 'Il va ACHETER un télescope : il n’en a pas encore.', 'Je vais bientôt m’acheter un télescope')},
  dx=[('B', 'You will hear “Bretagne”. Listen to when the conference is.', 'Vous entendrez « Bretagne ». Écoutez quand a lieu la conférence.', 'le mois prochain'), ('E', 'You will hear “télescope”. Listen to the tense: “Je vais bientôt…”.', 'Vous entendrez « télescope ». Écoutez le temps : « Je vais bientôt… ».', 'Je vais bientôt m’acheter un télescope')],
  heard={'A': [('de rater le mariage de ma sœur', 'to miss my sister’s wedding')], 'D': [('à cuisiner et à lire seul chez moi', 'cooking and reading alone at home')],
         'B': [('le mois prochain', 'next month')], 'C': [('certains aspects de ma vie sont peu ordinaires', 'some aspects of my life are unusual')], 'E': [('Je vais bientôt m’acheter un télescope', 'I will soon buy a telescope')]}))
