# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · May/June 2022 · Paper 12'; CODE = '0520/12/M/J/22'
CH_LABELS = {'c9': 'Q9–14 Parc aquatique', 'c15': 'Q15–19 Vacances de Sylvie', 'c20': 'Q20–24 Rafik', 'c25': 'Q25–28 Rafik (2)', 'c29': 'Q29–34 Bastien', 'c35': 'Q35–37 Élise'}
SIL_DROP = (8,)
C9_T = 7
Q = []
Q.append(P(1, 'Qu’est-ce qui est près de l’office de tourisme ?', 'What is near the tourist office?', {'A': ('la rivière', 'the river'), 'B': ('le zoo', 'the zoo'), 'C': ('la mairie', 'the town hall'), 'D': ('la fontaine', 'the fountain')},
  'L’office de tourisme est près de la rivière', heard={'A': [('près de la rivière', 'near the river')]}))
Q.append(P(2, 'À quelle heure ouvre le château ?', 'At what time does the castle open?', {'A': ('10h00', '10:00'), 'B': ('10h15', '10:15'), 'C': ('10h30', '10:30'), 'D': ('10h45', '10:45')},
  'Le château ouvre à 10 heures 15', heard={'B': [('10 heures 15', '10:15')]}))
Q.append(P(3, 'Après, où pouvez-vous aller ?', 'Afterwards, where can you go?', {'A': ('à la cathédrale', 'to the cathedral'), 'B': ('au marché', 'to the market'), 'C': ('au centre commercial', 'to the shopping centre'), 'D': ('au parc', 'to the park')},
  'aller à la cathédrale', heard={'A': [('à la cathédrale', 'to the cathedral')]}))
Q.append(P(4, 'Quel parfum de glace la vendeuse propose-t-elle ?', 'Which ice-cream flavour does the seller suggest?', {'A': ('cerise', 'cherry'), 'B': ('citron', 'lemon'), 'C': ('framboise', 'raspberry'), 'D': ('pêche', 'peach')},
  'Les glaces à la framboise sont très bonnes', heard={'C': [('à la framboise', 'raspberry')]}))
Q.append(P(5, 'Quel est le plat du jour ?', 'What is the dish of the day?', {'A': ('du poisson', 'fish'), 'B': ('un steak', 'a steak'), 'C': ('des pâtes', 'pasta'), 'D': ('du poulet', 'chicken')},
  'comme plat du jour, nous avons des pâtes', heard={'C': [('des pâtes', 'pasta')]}))
Q.append(P(6, 'Qu’est-ce qu’il y a sur la table ?', 'What is on the table?', {'A': ('des lunettes', 'glasses'), 'B': ('un portefeuille', 'a wallet'), 'C': ('des clés', 'keys'), 'D': ('un téléphone', 'a phone')},
  'Vous avez laissé votre portefeuille sur la table', heard={'B': [('votre portefeuille', 'your wallet')]}))
Q.append(P(7, 'Qu’est-ce qui ne marche pas dans votre chambre ?', 'What is not working in your room?', {'A': ('la lampe', 'the lamp'), 'B': ('la douche', 'the shower'), 'C': ('la télévision', 'the television'), 'D': ('le chauffage', 'the heating')},
  'Le chauffage ne marche pas', heard={'D': [('Le chauffage ne marche pas', 'the heating doesn’t work')]}))
Q.append(P(8, 'Quelle activité votre amie propose-t-elle ?', 'What activity does your friend suggest?', {'A': ('jouer au tennis', 'play tennis'), 'B': ('faire une randonnée', 'go for a hike'), 'C': ('jouer au bowling', 'go bowling'), 'D': ('aller au spectacle', 'go to a show')},
  'on pourrait faire une randonnée', heard={'B': [('faire une randonnée', 'go for a hike')]}))
Q.append(P(9, 'Le parc est ouvert du 1er mai au 8 :', 'The park is open from 1 May to the 8th of:', {'A': ('juillet', 'July'), 'B': ('août', 'August'), 'C': ('septembre', 'September'), 'D': ('octobre', 'October')},
  'du premier mai au 8 septembre', heard={'C': [('au 8 septembre', 'to 8 September')]}))
Q.append(P(10, 'Pour arriver au parc, prenez la ligne :', 'To get to the park, take line:', {'A': ('5', '5'), 'B': ('7', '7'), 'C': ('9', '9'), 'D': ('11', '11')},
  'prenez la ligne numéro 9', heard={'C': [('la ligne numéro 9', 'line number 9')]}))
Q.append(P(11, 'Pour les petits enfants :', 'For small children:', {'A': ('une aire de jeux', 'a playground'), 'B': ('une promenade à poney', 'pony rides'), 'C': ('un petit train', 'a little train'), 'D': ('un spectacle de marionnettes', 'a puppet show')},
  'on a aménagé une nouvelle aire de jeux', heard={'A': [('une nouvelle aire de jeux', 'a new playground')]}))
Q.append(P(12, 'Dans la piscine à vagues, on peut :', 'In the wave pool, you can:', {'A': ('se baigner', 'bathe'), 'B': ('faire du surf', 'surf'), 'C': ('jouer au ballon', 'play ball'), 'D': ('se reposer', 'rest')},
  's’amuser à faire du surf', heard={'B': [('faire du surf', 'surf')]}))
Q.append(P(13, 'Au café, on peut déguster :', 'In the café, you can taste:', {'A': ('des frites', 'chips'), 'B': ('un sandwich', 'a sandwich'), 'C': ('une pizza', 'a pizza'), 'D': ('une crêpe', 'a pancake')},
  'une de nos délicieuses pizzas', heard={'C': [('délicieuses pizzas', 'delicious pizzas')]}))
Q.append(P(14, 'Dans la boutique, achetez :', 'In the shop, buy:', {'A': ('un bracelet', 'a wristband'), 'B': ('des billets', 'tickets'), 'C': ('un maillot de bain', 'swimwear'), 'D': ('une casquette', 'a cap')},
  'acheter votre bracelet de paiement', heard={'A': [('votre bracelet de paiement', 'your payment wristband')]}))
LETTER = dict(opts={'A': ('va travailler pendant ses vacances.', 'is going to work during the holidays.'), 'B': ('voudrait faire une croisière.', 'would like to go on a cruise.'),
                    'C': ('veut emmener son animal domestique.', 'wants to take their pet.'), 'D': ('a envie de se relaxer à l’étranger.', 'wants to relax abroad.'),
                    'E': ('préférerait faire du camping.', 'would prefer to go camping.'), 'F': ('va faire du sport.', 'is going to do sport.')},
  who={'D': 'La mère de Sylvie', 'C': 'Le père de Sylvie', 'A': 'Arnaud', 'F': 'Mylène', 'E': 'Sylvie'},
  other=('someone else', 'quelqu’un d’autre'), all=('the family', 'aucun d’eux'), quote_me=True,
  heard={'D': [('aller se reposer dans un hôtel au bord de la mer dans un autre pays', 'go and rest in a seaside hotel in another country')], 'C': [('il ne veut pas partir sans Max, notre chien', 'he doesn’t want to leave without Max, our dog')],
         'A': [('Il a trouvé un petit job comme caissier', 'he has found a small job as a cashier')], 'F': [('alors elle va essayer une autre', 'so she will try another')], 'E': [('dans une tente', 'in a tent')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'aller se reposer dans un hôtel au bord de la mer dans un autre pays'))
Q.append(LET(16, LETTER['who'], 'il ne veut pas partir sans Max, notre chien'))
Q.append(LET(17, LETTER['who'], 'Il a trouvé un petit job comme caissier'))
Q.append(LET(18, LETTER['who'], 'alors elle va essayer une autre'))
Q.append(LET(19, LETTER['who'], 'dans une tente'))
# ---- Rafik 1
Q.append(T(20, 'Rafik habite…', 'Rafik lives…', {'A': ('sur la côte.', 'on the coast.'), 'B': ('près de Marrakech.', 'near Marrakech.'), 'C': ('dans une zone rurale.', 'in a rural area.')},
  'J’habite à la campagne', x={'B': ('opp', 'It is 4 HOURS from Marrakech: not near.', 'C’est à 4 HEURES de Marrakech : pas près.', 'à 4 heures de la ville de Marrakech')},
  dx=[('B', 'You will hear “Marrakech”. Listen to “à 4 heures de…”.', 'Vous entendrez « Marrakech ». Écoutez « à 4 heures de… ».', 'à 4 heures de la ville de Marrakech')],
  heard={'C': [('J’habite à la campagne', 'I live in the countryside')], 'B': [('à 4 heures de la ville de Marrakech', '4 hours from the city of Marrakech')]}))
Q.append(T(21, 'Dans la région de Rafik, les touristes aiment…', 'In Rafik’s region, tourists like…', {'A': ('se promener à la montagne.', 'walking in the mountains.'), 'B': ('visiter les sites anciens.', 'visiting ancient sites.'), 'C': ('admirer les beaux paysages.', 'admiring the beautiful scenery.')},
  'On vient surtout voir des sites anciens', x={'A': ('heard', 'The region is mountainous, but people come “surtout” for ancient sites.', 'La région est montagneuse, mais on vient « surtout » pour les sites anciens.', 'C’est une région montagneuse assez touristique')},
  dx=[('A', 'You will hear “montagneuse”. Listen to “On vient surtout…”.', 'Vous entendrez « montagneuse ». Écoutez « On vient surtout… ».', 'C’est une région montagneuse assez touristique')],
  heard={'B': [('On vient surtout voir des sites anciens', 'people come mainly to see ancient sites')], 'A': [('C’est une région montagneuse assez touristique', 'it is a fairly touristy mountainous region')]}))
Q.append(T(22, 'Hamza trouve son emploi de serveur…', 'Hamza finds his job as a waiter…', {'A': ('épuisant.', 'exhausting.'), 'B': ('intéressant.', 'interesting.'), 'C': ('mal payé.', 'badly paid.')},
  'il trouve ce métier très fatigant', x={'B': ('opp', 'It does NOT really interest him.', 'Ça NE l’intéresse PAS tellement.', 'Ça ne l’intéresse pas tellement')},
  dx=[('B', 'You will hear “l’intéresse”. Listen to “ne… pas tellement”.', 'Vous entendrez « l’intéresse ». Écoutez « ne… pas tellement ».', 'Ça ne l’intéresse pas tellement')],
  heard={'A': [('il trouve ce métier très fatigant', 'he finds this job very tiring')], 'B': [('Ça ne l’intéresse pas tellement', 'it doesn’t really interest him')]}))
Q.append(T(23, 'Omar…', 'Omar…', {'A': ('s’occupe de la ferme.', 'looks after the farm.'), 'B': ('vient de déménager.', 'has just moved.'), 'C': ('gagne sa vie à Casablanca.', 'earns his living in Casablanca.')},
  'Omar, qui est policier à Casablanca', x={'A': ('heard', 'It is their MOTHER who looks after the farm.', 'C’est leur MÈRE qui s’occupe de la ferme.', 'Ma mère, elle, se charge de la ferme')},
  dx=[('A', 'You will hear “la ferme”. Check WHO looks after it.', 'Vous entendrez « la ferme ». Vérifiez QUI s’en occupe.', 'Ma mère, elle, se charge de la ferme')],
  heard={'C': [('Omar, qui est policier à Casablanca', 'Omar, who is a policeman in Casablanca')], 'A': [('Ma mère, elle, se charge de la ferme', 'my mother looks after the farm')]}))
Q.append(T(24, 'Cette année, le père de Rafik…', 'This year, Rafik’s father…', {'A': ('a moins de responsabilités.', 'has fewer responsibilities.'), 'B': ('voudrait prendre sa retraite.', 'would like to retire.'), 'C': ('fait partie du conseil municipal.', 'is on the town council.')},
  'cette année, il est devenu conseiller', x={'A': ('opp', 'He has MANY responsibilities in the village.', 'Il a BEAUCOUP de responsabilités dans le village.', 'Il a beaucoup de responsabilités dans le village')},
  dx=[('A', 'You will hear “responsabilités”. Listen to “beaucoup de…”.', 'Vous entendrez « responsabilités ». Écoutez « beaucoup de… ».', 'Il a beaucoup de responsabilités dans le village')],
  heard={'C': [('cette année, il est devenu conseiller', 'this year, he became a councillor')], 'A': [('Il a beaucoup de responsabilités dans le village', 'he has a lot of responsibilities in the village')]}))
# ---- Rafik 2
Q.append(T(25, 'Dans le village de Rafik, beaucoup de jeunes…', 'In Rafik’s village, many young people…', {'A': ('arrêtent leurs études.', 'stop their studies.'), 'B': ('obtiennent un diplôme.', 'get a diploma.'), 'C': ('vivent chez leurs grands-parents.', 'live with their grandparents.')},
  'beaucoup de jeunes quittent l’école à', x={'B': ('opp', 'They have NO diplomas.', 'Ils n’ont PAS de diplômes.', 'Alors, ils n’ont pas de diplômes')},
  dx=[('B', 'You will hear “diplômes”. Listen to “ils n’ont pas de…”.', 'Vous entendrez « diplômes ». Écoutez « ils n’ont pas de… ».', 'Alors, ils n’ont pas de diplômes')],
  heard={'A': [('beaucoup de jeunes quittent l’école à', 'many young people leave school at')], 'B': [('Alors, ils n’ont pas de diplômes', 'so they have no diplomas')]}))
Q.append(T(26, 'Dans l’avenir, Rafik va…', 'In the future, Rafik will…', {'A': ('être obligé de louer un appartement.', 'be obliged to rent a flat.'), 'B': ('poursuivre son éducation.', 'continue his education.'), 'C': ('se marier.', 'get married.')},
  'j’ai l’intention de continuer mes études', x={'A': ('heard', 'He will be obliged to go to town, not to rent a flat.', 'Il sera obligé d’aller en ville, pas de louer un appartement.', 'Je serai obligé d’aller en ville')},
  dx=[('A', 'You will hear “obligé”. Listen to what he is obliged to do.', 'Vous entendrez « obligé ». Écoutez ce qu’il est obligé de faire.', 'Je serai obligé d’aller en ville')],
  heard={'B': [('j’ai l’intention de continuer mes études', 'I intend to continue my studies')], 'A': [('Je serai obligé d’aller en ville', 'I will have to go to town')]}))
Q.append(T(27, 'Rafik pense que la vie en ville est…', 'Rafik thinks life in town is…', {'A': ('bruyante.', 'noisy.'), 'B': ('agréable.', 'pleasant.'), 'C': ('chère.', 'expensive.')},
  'Je n’aime pas le bruit et la pollution', x={'B': ('opp', 'Life there is NOT pleasant.', 'La vie n’y est PAS agréable.', 'La vie n’y est pas agréable')},
  dx=[('B', 'You will hear “agréable”. Listen to “n’y est pas…”.', 'Vous entendrez « agréable ». Écoutez « n’y est pas… ».', 'La vie n’y est pas agréable')],
  heard={'A': [('Je n’aime pas le bruit et la pollution', 'I don’t like the noise and the pollution')], 'B': [('La vie n’y est pas agréable', 'life there is not pleasant')]}))
Q.append(T(28, 'Selon Rafik, ses amis…', 'According to Rafik, his friends…', {'A': ('voudraient faire comme lui.', 'would like to do as he does.'), 'B': ('préfèrent se distraire.', 'prefer to amuse themselves.'), 'C': ('veulent améliorer leur vie.', 'want to improve their lives.')},
  'ils aiment mieux surfer sur Internet', x={'A': ('opp', 'His friends LAUGH AT him.', 'Ses copains SE MOQUENT de lui.', 'Mes copains se moquent de moi'), 'C': ('opp', 'It is HE who will improve the villagers’ lives.', 'C’est LUI qui va améliorer la vie des habitants.', 'je vais')},
  dx=[('A', 'You will hear “mes copains”. Listen to “se moquent de moi”.', 'Vous entendrez « mes copains ». Écoutez « se moquent de moi ».', 'Mes copains se moquent de moi')],
  heard={'B': [('ils aiment mieux surfer sur Internet', 'they prefer surfing the internet')], 'A': [('Mes copains se moquent de moi', 'my friends make fun of me')]}))
# ---- Bastien
Q.append(T(29, 'Bastien dit que Paul…', 'Bastien says that Paul…', {'A': ('est plus âgé que lui.', 'is older than him.'), 'B': ('est moins grand.', 'is shorter.'), 'C': ('a un caractère difficile.', 'has a difficult character.'), 'D': ('lui ressemble physiquement.', 'looks like him.')},
  'Nous faisons le même poids et la même taille', x={'A': ('opp', 'They are TWINS: same birthday.', 'Ce sont des JUMEAUX : même anniversaire.', 'J’ai un frère jumeau qui s’appelle Paul'), 'B': ('opp', 'They are the SAME height.', 'Ils font la MÊME taille.', 'Nous faisons le même poids et la même taille')},
  dx=[('A', 'You will hear “mon frère”. Listen to “jumeau”.', 'Vous entendrez « mon frère ». Écoutez « jumeau ».', 'J’ai un frère jumeau qui s’appelle Paul'), ('B', 'You will hear “taille”. Listen to “la même…”.', 'Vous entendrez « taille ». Écoutez « la même… ».', 'Nous faisons le même poids et la même taille')],
  heard={'D': [('Nous faisons le même poids et la même taille', 'we have the same weight and the same height')], 'A': [('J’ai un frère jumeau qui s’appelle Paul', 'I have a twin brother called Paul')]}))
Q.append(T(30, 'Quand ils étaient jeunes écoliers, Bastien et Paul…', 'When they were young schoolboys, Bastien and Paul…', {'A': ('se vexaient souvent.', 'often got offended.'), 'B': ('trompaient les professeurs.', 'fooled the teachers.'), 'C': ('arrivaient toujours à l’heure.', 'always arrived on time.'), 'D': ('répondaient bien en classe.', 'answered well in class.')},
  'faire des blagues à nos professeurs', x={'A': ('heard', 'It was the TEACHER who was very offended.', 'C’est le PROF qui était très vexé.', 'Le prof a été très'), 'D': ('heard', 'They answered for each other at roll call.', 'Ils répondaient l’un pour l’autre à l’appel.', 'Paul répondait pour moi et moi, je répondais pour lui')},
  dx=[('A', 'You will hear “vexé”. Check WHO was offended.', 'Vous entendrez « vexé ». Vérifiez QUI.', 'Le prof a été très'), ('D', 'You will hear “répondait”. Listen to “pour moi… pour lui”.', 'Vous entendrez « répondait ». Écoutez « pour moi… pour lui ».', 'Paul répondait pour moi et moi, je répondais pour lui')],
  heard={'B': [('faire des blagues à nos professeurs', 'play jokes on our teachers')], 'A': [('Le prof a été très', 'the teacher was very')], 'D': [('Paul répondait pour moi et moi, je répondais pour lui', 'Paul answered for me and I answered for him')]}))
Q.append(T(31, 'Au collège, Bastien et Paul…', 'At secondary school, Bastien and Paul…', {'A': ('trouvaient les profs sympa.', 'found the teachers nice.'), 'B': ('supportaient mal la situation.', 'put up badly with the situation.'), 'C': ('étudiaient les mêmes matières.', 'studied the same subjects.'), 'D': ('étaient souvent de bonne humeur.', 'were often in a good mood.')},
  'nous commencions à en avoir assez de tout ça', x={'D': ('opp', 'They were often in a BAD mood at home.', 'Ils étaient souvent de MAUVAISE humeur à la maison.', 'nous étions souvent de mauvaise humeur')},
  dx=[('D', 'You will hear “humeur”. Listen to the adjective before it.', 'Vous entendrez « humeur ». Écoutez l’adjectif avant.', 'nous étions souvent de mauvaise humeur')],
  heard={'B': [('nous commencions à en avoir assez de tout ça', 'we were starting to be fed up with all that')], 'D': [('nous étions souvent de mauvaise humeur', 'we were often in a bad mood')]}))
Q.append(T(32, 'Comment les parents de Bastien et Paul ont-ils réagi au problème ?', 'How did Bastien and Paul’s parents react to the problem?', {'A': ('Ils ont organisé une grande fête pour leur anniversaire.', 'They organised a big party for their birthday.'), 'B': ('Ils leur ont donné régulièrement des cadeaux.', 'They gave them presents regularly.'), 'C': ('Ils ont fait de leur mieux pour leurs fils.', 'They did their best for their sons.'), 'D': ('Ils leur ont dit de rester calmes.', 'They told them to stay calm.')},
  'ils faisaient tout leur possible', x={'B': ('heard', 'They gave concert tickets ONCE, for their birthday: not regularly.', 'Ils ont offert des places de concert UNE FOIS, pour l’anniversaire : pas régulièrement.', 'Pour notre anniversaire, mes parents nous ont même offert 2 places')},
  dx=[('B', 'You will hear “offert”. Check how often.', 'Vous entendrez « offert ». Vérifiez combien de fois.', 'Pour notre anniversaire, mes parents nous ont même offert 2 places')],
  heard={'C': [('ils faisaient tout leur possible', 'they did everything possible')], 'B': [('Pour notre anniversaire, mes parents nous ont même offert 2 places', 'for our birthday, my parents even gave us 2 tickets')]}))
Q.append(T(33, 'Qu’est-ce qui s’est passé ensuite ?', 'What happened next?', {'A': ('Bastien et Paul ont demandé à être internes.', 'Bastien and Paul asked to be boarders.'), 'B': ('Le principal a parlé avec les parents de Bastien et Paul.', 'The headteacher spoke with Bastien and Paul’s parents.'), 'C': ('Bastien et Paul ont étudié dans des classes différentes.', 'Bastien and Paul studied in different classes.'), 'D': ('Bastien et Paul sont sortis plus souvent ensemble.', 'Bastien and Paul went out together more often.')},
  'avons décidé de ne plus être dans la même classe', x={'B': ('heard', 'The TWINS spoke with the headteacher, not the parents.', 'Ce sont les JUMEAUX qui ont parlé au principal, pas les parents.', 'nous avons parlé avec le principal du collège')},
  dx=[('B', 'You will hear “le principal”. Check WHO spoke with him.', 'Vous entendrez « le principal ». Vérifiez QUI lui a parlé.', 'nous avons parlé avec le principal du collège')],
  heard={'C': [('avons décidé de ne plus être dans la même classe', 'decided not to be in the same class any more')], 'B': [('nous avons parlé avec le principal du collège', 'we spoke with the head of the school')]}))
Q.append(T(34, 'En quoi Bastien est-il différent maintenant ?', 'In what way is Bastien different now?', {'A': ('Il a une nouvelle coiffure.', 'He has a new hairstyle.'), 'B': ('Il porte des vêtements classiques.', 'He wears smart clothes.'), 'C': ('Il est plus proche de ses parents.', 'He is closer to his parents.'), 'D': ('Il est moins égoïste.', 'He is less selfish.')},
  'Moi je me suis fait couper', x={'B': ('heard', 'It is PAUL who dresses in a classic style.', 'C’est PAUL qui s’habille de façon classique.', 'Paul s’habille plutôt classique'), 'C': ('heard', 'They are close to EACH OTHER, not to their parents.', 'Ils sont proches L’UN DE L’AUTRE, pas de leurs parents.', 'nous nous entendons mieux et nous sommes très')},
  dx=[('B', 'You will hear “classique”. Check WHO dresses that way.', 'Vous entendrez « classique ». Vérifiez QUI.', 'Paul s’habille plutôt classique'), ('C', 'You will hear “très proches”. Check proche de QUI.', 'Vous entendrez « très proches ». Vérifiez proches de QUI.', 'nous nous entendons mieux et nous sommes très')],
  heard={'A': [('Moi je me suis fait couper', 'I had my hair cut')], 'B': [('Paul s’habille plutôt classique', 'Paul dresses rather smartly')], 'C': [('nous nous entendons mieux et nous sommes très', 'we get on better and we are very')]}))
# ---- Élise
Q.append(TWO(35, {'A': ('Élise a toujours été passionnée par l’histoire.', 'Élise has always been passionate about history.'), 'B': ('Plus jeune, Élise adorait visiter des musées.', 'When younger, Élise loved visiting museums.'),
  'C': ('Élise trouvait son prof d’histoire-géo agaçant.', 'Élise found her history-geography teacher annoying.'), 'D': ('Élise a choisi de faire un bac scientifique.', 'Élise chose to do a science baccalauréat.'),
  'E': ('Les parents d’Élise l’ont persuadée d’entrer en faculté d’histoire.', 'Élise’s parents persuaded her to go to university to study history.')},
  ['le prof m’énervait', 'mes parents m’ont convaincue de'],
  x={'A': ('opp', 'She has been passionate for only SIX years.', 'Elle est passionnée depuis SEULEMENT six ans.', 'ça me passionne vraiment depuis seulement 6 ans'), 'B': ('opp', 'Museums used to BORE her.', 'Les musées l’ENNUYAIENT.', 'ça m’ennuyait'), 'D': ('opp', 'She did an ELECTRONICS baccalauréat at a technical lycée.', 'Elle a fait un bac ÉLECTRONIQUE dans un lycée technique.', 'j’ai fait un bac électronique au lycée technique')},
  dx=[('A', 'You will hear “passionne”. Listen to “depuis seulement 6 ans”.', 'Vous entendrez « passionne ». Écoutez « depuis seulement 6 ans ».', 'ça me passionne vraiment depuis seulement 6 ans'), ('B', 'You will hear “un musée”. Listen to the verb at the end.', 'Vous entendrez « un musée ». Écoutez le verbe à la fin.', 'ça m’ennuyait')],
  heard={'C': [('le prof m’énervait', 'the teacher got on my nerves')], 'E': [('mes parents m’ont convaincue de', 'my parents convinced me to')],
         'A': [('ça me passionne vraiment depuis seulement 6 ans', 'I have only really been passionate about it for 6 years')], 'B': [('ça m’ennuyait', 'it bored me')], 'D': [('j’ai fait un bac électronique au lycée technique', 'I did an electronics bac at the technical lycée')]}))
Q.append(TWO(36, {'A': ('À l’université, Élise s’est intéressée de nouveau à l’audiovisuel.', 'At university, Élise became interested in audiovisual work again.'), 'B': ('Un copain a suggéré à Élise de présenter une émission.', 'A friend suggested that Élise present a programme.'),
  'C': ('Plus de 3000 spectateurs ont partagé la première émission d’Élise.', 'More than 3000 viewers shared Élise’s first programme.'), 'D': ('Dans ses émissions, Élise parlait surtout de monuments historiques.', 'In her programmes, Élise talked mainly about historic monuments.'),
  'E': ('Sans l’aide de David, Élise aurait eu moins de succès.', 'Without David’s help, Élise would have had less success.')},
  ['ma passion pour l’audiovisuel est aussi revenue', 'Sans lui, je n’aurais pas eu autant de succès'],
  x={'B': ('opp', 'It was HER idea to launch the programme.', 'C’est ELLE qui a eu l’idée de lancer l’émission.', 'j’ai eu l’idée de lancer une émission historique sur le Web'), 'C': ('opp', 'ALMOST 3000 viewers, not more than 3000.', 'PRESQUE 3000 spectateurs, pas plus de 3000.', 'presque 3000 spectateurs l’ont partagée'), 'D': ('opp', 'She talked about great historical FIGURES, not monuments.', 'Elle parlait de grands PERSONNAGES historiques, pas de monuments.', 'sur les grands personnages historiques')},
  dx=[('B', 'You will hear “l’idée”. Check WHOSE idea.', 'Vous entendrez « l’idée ». Vérifiez À QUI.', 'j’ai eu l’idée de lancer une émission historique sur le Web'), ('C', 'You will hear “3000 spectateurs”. Listen to the word before.', 'Vous entendrez « 3000 spectateurs ». Écoutez le mot avant.', 'presque 3000 spectateurs l’ont partagée')],
  heard={'A': [('ma passion pour l’audiovisuel est aussi revenue', 'my passion for audiovisual work came back too')], 'E': [('Sans lui, je n’aurais pas eu autant de succès', 'without him I wouldn’t have had as much success')],
         'B': [('j’ai eu l’idée de lancer une émission historique sur le Web', 'I had the idea of launching a history programme on the web')], 'C': [('presque 3000 spectateurs l’ont partagée', 'almost 3000 viewers shared it')], 'D': [('sur les grands personnages historiques', 'on great historical figures')]}))
Q.append(TWO(37, {'A': ('Les spectateurs d’Élise sont tous des adolescents.', 'Élise’s viewers are all teenagers.'), 'B': ('Élise voudrait maintenant écrire une bande dessinée.', 'Élise would now like to write a comic strip.'),
  'C': ('Élise veut encourager les spectateurs à apprécier leur culture historique.', 'Élise wants to encourage viewers to appreciate their historical culture.'), 'D': ('Pour Élise, gagner beaucoup d’argent est essentiel.', 'For Élise, earning a lot of money is essential.'),
  'E': ('Si Élise faisait un autre métier elle serait très triste.', 'If Élise did another job she would be very sad.')},
  ['J’ai envie de pousser les gens à s’intéresser à leur culture historique', 'je serais vraiment malheureuse dans la vie'],
  x={'A': ('opp', 'Mostly 13–18, but she also gets messages from much OLDER fans.', 'Surtout 13–18 ans, mais aussi des fans beaucoup PLUS ÂGÉS.', 'mais je reçois aussi des messages de fans beaucoup'), 'B': ('opp', 'She has ALREADY finished the comic strip.', 'Elle A DÉJÀ terminé la bande dessinée.', 'Je viens de la terminer et elle sera bientôt publiée'), 'D': ('opp', 'A big salary is NOT the most important thing.', 'Un gros salaire n’est PAS la chose la plus importante.', 'un gros salaire n’est pas la chose la plus importante')},
  dx=[('A', 'You will hear “des jeunes entre 13 et 18 ans”. Listen to “mais… aussi…”.', 'Vous entendrez « des jeunes entre 13 et 18 ans ». Écoutez « mais… aussi… ».', 'mais je reçois aussi des messages de fans beaucoup'), ('D', 'You will hear “gagner ma vie / gros salaire”. Listen to “n’est pas la chose la plus importante”.', 'Vous entendrez « gagner ma vie / gros salaire ». Écoutez « n’est pas la chose la plus importante ».', 'un gros salaire n’est pas la chose la plus importante')],
  heard={'C': [('J’ai envie de pousser les gens à s’intéresser à leur culture historique', 'I want to push people to take an interest in their historical culture')], 'E': [('je serais vraiment malheureuse dans la vie', 'I would be truly unhappy in life')],
         'A': [('mais je reçois aussi des messages de fans beaucoup', 'but I also get messages from fans who are much')], 'B': [('Je viens de la terminer et elle sera bientôt publiée', 'I have just finished it and it will soon be published')], 'D': [('un gros salaire n’est pas la chose la plus importante', 'a big salary is not the most important thing')]}))
