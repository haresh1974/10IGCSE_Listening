# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · March 2021 · Paper 12'; CODE = '0520/12/F/M/21'
CH_LABELS = {'c9': 'Q9–14 Ville de Bonchamps', 'c15': 'Q15–19 La famille d’Alex', 'c20': 'Q20–24 Élodie', 'c25': 'Q25–28 Élodie (2)', 'c29': 'Q29–34 Antoine', 'c35': 'Q35–37 Malika'}
Q = []
Q.append(P(1, 'Quel est le numéro de votre chambre ?', 'What is your room number?', {'A': ('8', '8'), 'B': ('9', '9'), 'C': ('10', '10'), 'D': ('11', '11')},
  'la chambre numéro 10', heard={'C': [('numéro 10', 'number 10')]}))
Q.append(P(2, 'Qu’est-ce qu’il y a dans votre chambre ?', 'What is there in your room?', {'A': ('des chocolats', 'chocolates'), 'B': ('des fruits', 'fruit'), 'C': ('un guide touristique', 'a tourist guide'), 'D': ('un journal', 'a newspaper')},
  'il y a un petit cadeau – des chocolats', heard={'A': [('des chocolats', 'chocolates')]}))
Q.append(P(3, 'Aujourd’hui, quel est le plat du jour ?', 'What is today’s dish of the day?', {'A': ('un steak', 'a steak'), 'B': ('du poulet', 'chicken'), 'C': ('des spaghettis', 'spaghetti'), 'D': ('du poisson', 'fish')},
  'le plat du jour c’est les spaghettis', heard={'C': [('les spaghettis', 'the spaghetti')]}))
Q.append(P(4, 'Quelle boisson le serveur propose-t-il ?', 'Which drink does the waiter offer?', {'A': ('de l’eau', 'water'), 'B': ('un soda', 'a soft drink'), 'C': ('du lait', 'milk'), 'D': ('du jus d’orange', 'orange juice')},
  'du jus d’orange frais', heard={'D': [('du jus d’orange frais', 'fresh orange juice')]}))
Q.append(P(5, 'Qu’est-ce qui ne marche pas dans votre chambre ?', 'What is not working in your room?', {'A': ('la télévision', 'the television'), 'B': ('la douche', 'the shower'), 'C': ('la lampe', 'the light'), 'D': ('la cafetière', 'the coffee machine')},
  'la télévision ne marche pas', heard={'A': [('la télévision', 'the television')]}))
Q.append(P(6, 'Demain, quel temps va-t-il faire ?', 'What will the weather be like tomorrow?', {'A': ('du soleil', 'sun'), 'B': ('de la pluie', 'rain'), 'C': ('du vent', 'wind'), 'D': ('des nuages', 'clouds')},
  'il va pleuvoir', heard={'B': [('il va pleuvoir', 'it’s going to rain')]}))
Q.append(P(7, 'Qu’est-ce qui est en promotion ?', 'What is on special offer?', {'A': ('les manteaux', 'coats'), 'B': ('les pantalons', 'trousers'), 'C': ('les T-shirts', 'T-shirts'), 'D': ('les casquettes', 'caps')},
  'une promotion sur les casquettes', heard={'D': [('les casquettes', 'the caps')]}))
Q.append(P(8, 'Quelle activité sportive pouvez-vous faire ?', 'Which sporting activity can you do?', {'A': ('du vélo', 'cycling'), 'B': ('de l’équitation', 'horse riding'), 'C': ('du canoë', 'canoeing'), 'D': ('du golf', 'golf')},
  'faire de l’équitation', heard={'B': [('de l’équitation', 'horse riding')]}))
Q.append(P(9, 'Office de tourisme ouvert tous les jours sauf le :', 'Tourist office open every day except:', {'A': ('jeudi', 'Thursday'), 'B': ('vendredi', 'Friday'), 'C': ('samedi', 'Saturday'), 'D': ('dimanche', 'Sunday')},
  'sauf le jeudi', heard={'A': [('sauf le jeudi', 'except Thursday')]}))
Q.append(P(10, 'Au lac, on peut :', 'At the lake, you can:', {'A': ('pêcher', 'fish'), 'B': ('nager', 'swim'), 'C': ('faire du ski nautique', 'water-ski'), 'D': ('faire de la planche à voile', 'windsurf')},
  'faire du ski nautique dans un grand lac', heard={'C': [('du ski nautique', 'water-skiing')]}))
Q.append(P(11, 'Pour les enfants :', 'For children:', {'A': ('une aire de jeux', 'a playground'), 'B': ('une salle de jeux vidéo', 'an arcade'), 'C': ('un cirque', 'a circus'), 'D': ('une ferme', 'a farm')},
  'une petite ferme où ils peuvent voir et toucher les animaux', heard={'D': [('une petite ferme', 'a small farm')]}))
Q.append(P(12, 'Dans le château, visitez :', 'In the castle, visit:', {'A': ('la salle à manger', 'the dining hall'), 'B': ('la cuisine', 'the kitchen'), 'C': ('la salle de musique', 'the music room'), 'D': ('la bibliothèque', 'the library')},
  'sa belle salle de musique', heard={'C': [('salle de musique', 'music room')]}))
Q.append(P(13, 'Dans le parc du château :', 'In the castle park:', {'A': ('des oiseaux', 'birds'), 'B': ('des arbres', 'trees'), 'C': ('des fleurs', 'flowers'), 'D': ('un camping-car', 'a camper van')},
  'des arbres magnifiques', heard={'B': [('des arbres magnifiques', 'magnificent trees')]}))
Q.append(P(14, 'Dans la salle des fêtes, il y a une exposition de :', 'In the function hall, there is an exhibition of:', {'A': ('photos', 'photos'), 'B': ('bols', 'bowls'), 'C': ('timbres', 'stamps'), 'D': ('pièces de monnaie', 'coins')},
  'une exposition de photos', heard={'A': [('une exposition de photos', 'a photo exhibition')]}))
LETTER = dict(opts={'A': ('s’entend bien avec Alex.', 'gets on well with Alex.'), 'B': ('joue de la guitare.', 'plays the guitar.'), 'C': ('fait beaucoup de bruit.', 'makes a lot of noise.'),
                    'D': ('aime faire du sport.', 'likes doing sport.'), 'E': ('quitte la maison tôt le matin.', 'leaves home early in the morning.'), 'F': ('adore jardiner.', 'loves gardening.')},
  who={'C': 'Le cousin', 'E': 'La mère', 'F': 'Le père', 'A': 'Le frère', 'D': 'La sœur'},
  other=('someone else', 'quelqu’un d’autre'), all=('the family', 'personne dans la famille'), quote_me=True,
  heard={'C': [('bruyant à la maison', 'noisy at home')], 'E': [('bonne heure travailler au bureau', 'early to work at the office')], 'F': [('Il adore planter et cultiver des légumes', 'he loves planting and growing vegetables')],
         'A': [('on ne se dispute jamais', 'we never argue')], 'D': [('elle joue au foot avec elles', 'she plays football with them')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'bruyant à la maison'))
Q.append(LET(16, LETTER['who'], 'bonne heure travailler au bureau'))
Q.append(LET(17, LETTER['who'], 'Il adore planter et cultiver des légumes'))
Q.append(LET(18, LETTER['who'], 'on ne se dispute jamais'))
Q.append(LET(19, LETTER['who'], 'elle joue au foot avec elles'))
# ---- Élodie 1
Q.append(T(20, 'Le père d’Élodie devait aller au Maroc pour…', 'Élodie’s father had to go to Morocco to…', {'A': ('y travailler.', 'work there.'), 'B': ('voir sa famille.', 'see his family.'), 'C': ('passer des vacances.', 'spend a holiday.')},
  'il avait trouvé un poste d’ingénieur', x={'C': ('opp', 'He told her during HER holiday; the move was for a job.', 'Il l’a annoncé pendant SES vacances ; le déménagement est pour un poste.', 'pendant mes vacances, mon père m’a annoncé')},
  dx=[('C', 'You will hear “vacances”. Listen to WHEN, not WHY.', 'Vous entendrez « vacances ». Écoutez QUAND, pas POURQUOI.', 'pendant mes vacances, mon père m’a annoncé')],
  heard={'A': [('il avait trouvé un poste d’ingénieur', 'he had found an engineer’s post')], 'C': [('pendant mes vacances, mon père m’a annoncé', 'during my holiday, my father announced to me')]}))
Q.append(T(21, 'Quelle a été la réaction d’Élodie en apprenant la nouvelle ?', 'What was Élodie’s reaction on hearing the news?', {'A': ('Elle a été surprise.', 'She was surprised.'), 'B': ('Elle a été malheureuse.', 'She was unhappy.'), 'C': ('Elle a été fâchée.', 'She was angry.')},
  'j’ai été triste d’apprendre cette nouvelle', x={'C': ('opp', 'She was NOT angry.', 'Elle N’a PAS été en colère.', 'Je n’ai pas été en colère')},
  dx=[('C', 'You will hear “en colère”. Listen to “Je n’ai pas été…”.', 'Vous entendrez « en colère ». Écoutez « Je n’ai pas été… ».', 'Je n’ai pas été en colère')],
  heard={'B': [('j’ai été triste d’apprendre cette nouvelle', 'I was sad to hear this news')], 'C': [('Je n’ai pas été en colère', 'I wasn’t angry')]}))
Q.append(T(22, 'À l’aéroport, Élodie ne voulait pas quitter…', 'At the airport, Élodie did not want to leave…', {'A': ('ses grands-parents.', 'her grandparents.'), 'B': ('ses animaux.', 'her pets.'), 'C': ('ses amies.', 'her friends.')},
  'Quitter mes amies était vraiment pénible pour moi', x={'A': ('opp', 'She said goodbye to her grandparents the DAY BEFORE.', 'Elle a dit au revoir à ses grands-parents la VEILLE.', 'j’ai dit au revoir à mes grands-parents')},
  dx=[('A', 'You will hear “mes grands-parents”. Listen to “la veille”.', 'Vous entendrez « mes grands-parents ». Écoutez « la veille ».', 'j’ai dit au revoir à mes grands-parents')],
  heard={'C': [('Quitter mes amies était vraiment pénible pour moi', 'leaving my friends was really painful for me')], 'A': [('j’ai dit au revoir à mes grands-parents', 'I said goodbye to my grandparents')]}))
Q.append(T(23, 'Au marché, Élodie a eu des problèmes avec…', 'At the market, Élodie had problems with…', {'A': ('la chaleur.', 'the heat.'), 'B': ('la communication.', 'communication.'), 'C': ('l’argent.', 'money.')},
  'Les marchands me parlaient en arabe et je ne comprenais rien', x={'A': ('opp', 'She LIKED the climate straight away.', 'Elle a tout de suite AIMÉ le climat.', 'J’ai tout de suite aimé le climat car il faisait chaud')},
  dx=[('A', 'You will hear “chaud”. Listen to “J’ai tout de suite aimé”.', 'Vous entendrez « chaud ». Écoutez « J’ai tout de suite aimé ».', 'J’ai tout de suite aimé le climat car il faisait chaud')],
  heard={'B': [('Les marchands me parlaient en arabe et je ne comprenais rien', 'the traders spoke to me in Arabic and I understood nothing')], 'A': [('J’ai tout de suite aimé le climat car il faisait chaud', 'I liked the climate straight away because it was hot')]}))
Q.append(T(24, 'Après un mois au Maroc, Élodie a voulu…', 'After a month in Morocco, Élodie wanted to…', {'A': ('découvrir le pays.', 'discover the country.'), 'B': ('rentrer chez elle en France.', 'go home to France.'), 'C': ('commencer un nouveau passe-temps.', 'start a new hobby.')},
  'décision de l’explorer avec mes parents', x={'B': ('opp', 'After a month she began to GET USED TO her new country.', 'Après un mois, elle a commencé à S’HABITUER à son nouveau pays.', 'j’ai commencé à m’habituer à mon nouveau pays et j’ai pris la')},
  dx=[('B', 'You will hear “mon nouveau pays”. Listen to “m’habituer”.', 'Vous entendrez « mon nouveau pays ». Écoutez « m’habituer ».', 'j’ai commencé à m’habituer à mon nouveau pays et j’ai pris la')],
  heard={'A': [('décision de l’explorer avec mes parents', 'decision to explore it with my parents')], 'B': [('j’ai commencé à m’habituer à mon nouveau pays et j’ai pris la', 'I began to get used to my new country and I made the')]}))
# ---- Élodie 2
Q.append(T(25, 'Avec qui Élodie a-t-elle appris un peu d’arabe ?', 'Who did Élodie learn a little Arabic with?', {'A': ('une camarade', 'a classmate'), 'B': ('la mère de Leila', 'Leila’s mother'), 'C': ('ses parents', 'her parents')},
  'qui m’a appris quelques phrases en arabe', x={'A': ('heard', 'Leila the classmate only INVITED her home; her MOTHER taught her.', 'Leila, la camarade, l’a seulement INVITÉE ; c’est sa MÈRE qui lui a appris.', 'une de mes camarades de classe, Leila, m’a invitée chez elle')},
  dx=[('A', 'You will hear “une camarade”. Listen to what SHE did.', 'Vous entendrez « une camarade ». Écoutez ce qu’ELLE a fait.', 'une de mes camarades de classe, Leila, m’a invitée chez elle')],
  heard={'B': [('qui m’a appris quelques phrases en arabe', 'who taught me a few phrases in Arabic')], 'A': [('une de mes camarades de classe, Leila, m’a invitée chez elle', 'one of my classmates, Leila, invited me to her home')]}))
Q.append(T(26, 'Les amies marocaines d’Élodie étaient…', 'Élodie’s Moroccan friends were…', {'A': ('drôles.', 'funny.'), 'B': ('disponibles.', 'available.'), 'C': ('bavardes.', 'chatty.')},
  'mes amies étaient toujours là pour moi', x={'A': ('heard', 'They had fun together, but “always there for me” is the point.', 'Elles s’amusaient ensemble, mais l’idée clé est « toujours là pour moi ».', 'on s’amusait bien')},
  dx=[('A', 'You will hear “on s’amusait bien”. Listen to “En plus…”.', 'Vous entendrez « on s’amusait bien ». Écoutez « En plus… ».', 'on s’amusait bien')],
  heard={'B': [('mes amies étaient toujours là pour moi', 'my friends were always there for me')], 'A': [('on s’amusait bien', 'we had a lot of fun')]}))
Q.append(T(27, 'Qu’est-ce qu’Élodie a aimé le plus au Maroc ?', 'What did Élodie like most in Morocco?', {'A': ('le paysage', 'the scenery'), 'B': ('l’ambiance', 'the atmosphere'), 'C': ('la nourriture', 'the food')},
  'surtout la beauté du pays', x={'C': ('heard', 'Food was one thing she liked, but “surtout” (above all) is the beauty of the country.', 'La cuisine en fait partie, mais « surtout » c’est la beauté du pays.', 'La cuisine, le soleil et surtout la beauté du pays')},
  dx=[('C', 'You will hear “la cuisine”. Listen to “et surtout…”.', 'Vous entendrez « la cuisine ». Écoutez « et surtout… ».', 'La cuisine, le soleil et surtout la beauté du pays')],
  heard={'A': [('surtout la beauté du pays', 'above all the beauty of the country')], 'C': [('La cuisine, le soleil et surtout la beauté du pays', 'the cooking, the sun and above all the beauty of the country')]}))
Q.append(T(28, 'Élodie dit qu’elle pourrait…', 'Élodie says she could…', {'A': ('trouver un job en France.', 'find a job in France.'), 'B': ('habiter dans un autre pays.', 'live in another country.'), 'C': ('faire une croisière.', 'go on a cruise.')},
  'je n’ai plus peur de vivre à l’étranger'))
# ---- Antoine
Q.append(T(29, 'Selon Antoine, quand on est enseignant, il faut…', 'According to Antoine, when you are a teacher, you have to…', {'A': ('travailler dur.', 'work hard.'), 'B': ('être enthousiaste.', 'be enthusiastic.'), 'C': ('aimer les enfants.', 'like children.'), 'D': ('être très actif.', 'be very active.')},
  'qui demande beaucoup de travail', x={'B': ('heard', 'It is his PUPILS’ enthusiasm that he loves.', 'C’est l’enthousiasme de ses ÉLÈVES qu’il adore.', 'j’adore voir l’enthousiasme de mes élèves')},
  dx=[('B', 'You will hear “l’enthousiasme”. Check WHOSE.', 'Vous entendrez « l’enthousiasme ». Vérifiez DE QUI.', 'j’adore voir l’enthousiasme de mes élèves')],
  heard={'A': [('qui demande beaucoup de travail', 'which demands a lot of work')], 'B': [('j’adore voir l’enthousiasme de mes élèves', 'I love seeing my pupils’ enthusiasm')]}))
Q.append(T(30, 'Antoine doit encourager les enfants à…', 'Antoine has to encourage the children to…', {'A': ('arriver à l’heure.', 'arrive on time.'), 'B': ('respecter le règlement scolaire.', 'respect the school rules.'), 'C': ('avoir l’esprit plus ouvert.', 'be more open-minded.'), 'D': ('faire partie d’une équipe sportive.', 'join a sports team.')},
  's’ouvrir sur le monde extérieur', x={'A': ('heard', 'Pupils arrive at 8:15 and he fetches them; no talk of punctuality.', 'Les élèves arrivent à 8h15 et il va les chercher ; pas de ponctualité.', 'Ils arrivent vers 8h15 et je vais les chercher dans la cour pour les conduire dans la classe')},
  dx=[('A', 'You will hear “8h15”. Is it about punctuality?', 'Vous entendrez « 8h15 ». S’agit-il de ponctualité ?', 'Ils arrivent vers 8h15 et je vais les chercher dans la cour pour les conduire dans la classe')],
  heard={'C': [('s’ouvrir sur le monde extérieur', 'to open up to the outside world')], 'A': [('Ils arrivent vers 8h15 et je vais les chercher dans la cour pour les conduire dans la classe', 'they arrive around 8:15 and I go and fetch them from the yard to take them to class')]}))
Q.append(T(31, 'Pendant l’année scolaire, Antoine devient moins…', 'During the school year, Antoine becomes less…', {'A': ('sage.', 'good/well-behaved.'), 'B': ('marrant.', 'fun.'), 'C': ('sévère.', 'strict.'), 'D': ('confiant.', 'confident.')},
  'je n’ai plus besoin d’être aussi sévère parce qu’ils sont plus sages', x={'A': ('opp', 'It is the PUPILS who become more well-behaved.', 'Ce sont les ÉLÈVES qui deviennent plus sages.', 'parce qu’ils sont plus sages'), 'D': ('opp', 'The pupils have MORE confidence in him.', 'Les élèves ont PLUS confiance en lui.', 'confiance en moi')},
  dx=[('A', 'You will hear “sages”. Check WHO.', 'Vous entendrez « sages ». Vérifiez QUI.', 'parce qu’ils sont plus sages'), ('D', 'You will hear “confiance”. Check WHO has more.', 'Vous entendrez « confiance ». Vérifiez QUI en a plus.', 'confiance en moi')],
  heard={'C': [('je n’ai plus besoin d’être aussi sévère parce qu’ils sont plus sages', 'I no longer need to be so strict because they are more well-behaved')], 'A': [('parce qu’ils sont plus sages', 'because they are more well-behaved')], 'D': [('confiance en moi', 'trust in me')]}))
Q.append(T(32, 'Que dit Antoine à propos de ses collègues ?', 'What does Antoine say about his colleagues?', {'A': ('Ils ne se parlent pas.', 'They do not talk to each other.'), 'B': ('Ils lui donnent des conseils.', 'They give him advice.'), 'C': ('Ils ont le sens de l’humour.', 'They have a sense of humour.'), 'D': ('Ils ne mangent pas avec les élèves.', 'They do not eat with the pupils.')},
  'Je demande souvent à mes collègues leur avis', x={'D': ('opp', 'Many pupils eat in the canteen WITH the teachers.', 'Beaucoup d’élèves déjeunent à la cantine AVEC les enseignants.', 'Beaucoup d’élèves déjeunent à la cantine avec les enseignants')},
  dx=[('D', 'You will hear “à la cantine”. Listen to “avec les enseignants”.', 'Vous entendrez « à la cantine ». Écoutez « avec les enseignants ».', 'Beaucoup d’élèves déjeunent à la cantine avec les enseignants')],
  heard={'B': [('Je demande souvent à mes collègues leur avis', 'I often ask my colleagues for their opinion')], 'D': [('Beaucoup d’élèves déjeunent à la cantine avec les enseignants', 'many pupils have lunch in the canteen with the teachers')]}))
Q.append(T(33, 'Comment les élèves peuvent-ils avoir une bonne note ?', 'How can the pupils get a good mark?', {'A': ('En travaillant en silence.', 'By working in silence.'), 'B': ('En faisant bien leurs devoirs.', 'By doing their homework well.'), 'C': ('En montrant leur motivation.', 'By showing their motivation.'), 'D': ('En faisant de beaux dessins.', 'By making nice drawings.')},
  'je vois qu’ils sont motivés', x={'B': ('heard', 'He only RETURNS the corrected homework.', 'Il RENDS seulement les devoirs corrigés.', 'je rends aux élèves leurs devoirs corrigés'), 'D': ('heard', 'Drawing is a free-choice activity at the end of the day, not a way to get marks.', 'Dessiner est une activité libre en fin de journée, pas pour la note.', 'faire des dessins')},
  dx=[('B', 'You will hear “devoirs”. Listen to the verb “rends”.', 'Vous entendrez « devoirs ». Écoutez le verbe « rends ».', 'je rends aux élèves leurs devoirs corrigés'), ('D', 'You will hear “des dessins”. What is it for?', 'Vous entendrez « des dessins ». C’est pour quoi ?', 'faire des dessins')],
  heard={'C': [('je vois qu’ils sont motivés', 'I see that they are motivated')], 'B': [('je rends aux élèves leurs devoirs corrigés', 'I give the pupils back their marked homework')], 'D': [('faire des dessins', 'make drawings')]}))
Q.append(T(34, 'À la fin de sa journée, que fait Antoine ?', 'At the end of his day, what does Antoine do?', {'A': ('Il rencontre ses collègues.', 'He meets his colleagues.'), 'B': ('Il fait des photocopies.', 'He makes photocopies.'), 'C': ('Il prend le train.', 'He takes the train.'), 'D': ('Il surveille des élèves.', 'He supervises pupils.')},
  'je dois assister à des réunions avec les', x={'C': ('opp', 'He takes the BUS, and only AFTER the meetings.', 'Il prend le BUS, et seulement APRÈS les réunions.', 'Avant de prendre le bus pour me rendre chez moi')},
  dx=[('C', 'You will hear “prendre”. Listen to WHAT he takes.', 'Vous entendrez « prendre ». Écoutez CE QU’il prend.', 'Avant de prendre le bus pour me rendre chez moi')],
  heard={'A': [('je dois assister à des réunions avec les', 'I have to attend meetings with the')], 'C': [('Avant de prendre le bus pour me rendre chez moi', 'before taking the bus to go home')]}))
# ---- Malika
Q.append(TWO(35, {'A': ('Malika a fait des études universitaires pendant 3 ans.', 'Malika studied at university for 3 years.'), 'B': ('Malika a été stagiaire dans une société à Paris.', 'Malika did a work placement in a company in Paris.'),
  'C': ('Malika avait toujours rêvé de visiter des pays lointains.', 'Malika had always dreamed of visiting faraway countries.'), 'D': ('Malika a demandé à Sophie de l’accompagner.', 'Malika asked Sophie to go with her.'),
  'E': ('Malika a préparé son voyage en lisant des livres.', 'Malika prepared her trip by reading books.')},
  ['après un stage en entreprise à Paris', 'depuis toute petite, je souhaitais faire l’expérience d’autres cultures'],
  x={'A': ('opp', 'She studied economics for FOUR years, not three.', 'Elle a étudié l’économie pendant QUATRE ans, pas trois.', 'J’ai étudié l’économie pendant quatre ans'), 'D': ('opp', 'It was SOPHIE who offered to go with her.', 'C’est SOPHIE qui a proposé de l’accompagner.', 'elle a proposé de m’accompagner'), 'E': ('opp', 'They researched by reading BLOGS online.', 'Elles ont fait des recherches en lisant des BLOGS.', 'en lisant des blogs en ligne')},
  dx=[('A', 'You will hear “pendant”. Listen to the number of years.', 'Vous entendrez « pendant ». Écoutez le nombre d’années.', 'J’ai étudié l’économie pendant quatre ans'), ('D', 'You will hear “Sophie”. Listen to WHO suggested it.', 'Vous entendrez « Sophie ». Écoutez QUI l’a suggéré.', 'elle a proposé de m’accompagner')],
  heard={'B': [('après un stage en entreprise à Paris', 'after a placement in a company in Paris')], 'C': [('depuis toute petite, je souhaitais faire l’expérience d’autres cultures', 'since I was little, I wished to experience other cultures')],
         'A': [('J’ai étudié l’économie pendant quatre ans', 'I studied economics for four years')], 'D': [('elle a proposé de m’accompagner', 'she offered to go with me')], 'E': [('en lisant des blogs en ligne', 'by reading blogs online')]}))
Q.append(TWO(36, {'A': ('Malika et Sophie ont d’abord visité l’Asie.', 'Malika and Sophie first visited Asia.'), 'B': ('Malika a pensé que les Indiens étaient très accueillants.', 'Malika thought the Indians were very welcoming.'),
  'C': ('Malika a trouvé certains monuments historiques ennuyeux.', 'Malika found some historic monuments boring.'), 'D': ('Malika a dû emprunter de l’argent à ses parents.', 'Malika had to borrow money from her parents.'),
  'E': ('Se déplacer dans certains pays coûtait cher.', 'Getting around in some countries was expensive.')},
  ['On a été très bien accueillies en Inde', 'on a beaucoup dépensé en moyens de transport'],
  x={'A': ('opp', 'They travelled in EUROPE first.', 'Elles ont d’abord voyagé en EUROPE.', 'On a d’abord voyagé en Europe'), 'C': ('opp', 'She was IMPRESSED by the beauty of the monuments.', 'Elle a été IMPRESSIONNÉE par la beauté des monuments.', 'j’ai vraiment été impressionnée par la beauté des'), 'D': ('opp', 'She did NOT want to ask her parents for money.', 'Elle NE voulait PAS demander d’argent à ses parents.', 'Je ne voulais pas demander de l’argent')},
  dx=[('A', 'You will hear “l’Asie”. Listen to “d’abord”.', 'Vous entendrez « l’Asie ». Écoutez « d’abord ».', 'On a d’abord voyagé en Europe'), ('D', 'You will hear “mes parents”. Listen to “Je ne voulais pas…”.', 'Vous entendrez « mes parents ». Écoutez « Je ne voulais pas… ».', 'Je ne voulais pas demander de l’argent')],
  heard={'B': [('On a été très bien accueillies en Inde', 'we were very warmly welcomed in India')], 'E': [('on a beaucoup dépensé en moyens de transport', 'we spent a lot on transport')],
         'A': [('On a d’abord voyagé en Europe', 'we first travelled in Europe')], 'C': [('j’ai vraiment été impressionnée par la beauté des', 'I was really impressed by the beauty of the')], 'D': [('Je ne voulais pas demander de l’argent', 'I didn’t want to ask for money')]}))
Q.append(TWO(37, {'A': ('On a volé le portable de Malika dans un café.', 'Malika’s phone was stolen in a café.'), 'B': ('Malika a toujours logé dans des auberges.', 'Malika always stayed in hostels.'),
  'C': ('Malika a parfois décidé de changer son itinéraire.', 'Malika sometimes decided to change her route.'), 'D': ('Malika pense qu’il est préférable de voyager pendant sa jeunesse.', 'Malika thinks it is better to travel while young.'),
  'E': ('Selon Malika, on s’amuse mieux en partant avec des amis.', 'According to Malika, you have more fun travelling with friends.')},
  ['il m’arrivait quelquefois', 'ne pas attendre d’être vieux pour faire le tour du monde'],
  x={'A': ('opp', 'She LOST her phone in a café; nobody stole it.', 'Elle a PERDU son portable dans un café ; on ne l’a pas volé.', 'J’ai perdu mon portable dans un café'), 'B': ('opp', 'Accommodation was not too expensive, but hostels are never mentioned.', 'Le logement n’était pas cher, mais on ne parle jamais d’auberges.', 'la nourriture et le logement n’étaient pas trop chers'), 'E': ('opp', 'She advises travelling with friends to stay SAFE, not for fun.', 'Elle conseille de partir avec des amis pour être en SÉCURITÉ, pas pour s’amuser.', 'partir avec des amis pour rester en sécurité')},
  dx=[('A', 'You will hear “mon portable”. Listen to the verb “perdu”.', 'Vous entendrez « mon portable ». Écoutez le verbe « perdu ».', 'J’ai perdu mon portable dans un café'), ('E', 'You will hear “des amis”. Listen to WHY.', 'Vous entendrez « des amis ». Écoutez POURQUOI.', 'partir avec des amis pour rester en sécurité')],
  heard={'C': [('il m’arrivait quelquefois', 'it sometimes happened to me')], 'D': [('ne pas attendre d’être vieux pour faire le tour du monde', 'not to wait until being old to go round the world')],
         'A': [('J’ai perdu mon portable dans un café', 'I lost my phone in a café')], 'B': [('la nourriture et le logement n’étaient pas trop chers', 'food and accommodation weren’t too expensive')], 'E': [('partir avec des amis pour rester en sécurité', 'go with friends to stay safe')]}))
