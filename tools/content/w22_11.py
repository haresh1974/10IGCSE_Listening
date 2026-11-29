# -*- coding: utf-8 -*-
from lbq import P, T, TWO, LET, N
TITLE = 'Listening · Oct/Nov 2022 · Paper 11'; CODE = '0520/11/O/N/22'
CH_LABELS = {'c9': 'Q9–14 Centre de vacances', 'c15': 'Q15–19 Émissions de télé', 'c20': 'Q20–24 Amandine', 'c25': 'Q25–28 Claire', 'c29': 'Q29–34 Noémie', 'c35': 'Q35–37 Ulysse'}
Q = []
Q.append(P(1, 'Qu’est-ce que Jacinthe vous propose ?', 'What does Jacinthe offer you?', {'A': ('du thé', 'tea'), 'B': ('du café', 'coffee'), 'C': ('une baguette', 'a baguette'), 'D': ('un croissant', 'a croissant')},
  'Est-ce que tu veux un croissant', heard={'D': [('un croissant', 'a croissant')]}))
Q.append(P(2, 'Où est la mère de Jacinthe ?', 'Where is Jacinthe’s mother?', {'A': ('dans le salon', 'in the living room'), 'B': ('dans le jardin', 'in the garden'), 'C': ('dans le bureau', 'in the office'), 'D': ('dans la salle à manger', 'in the dining room')},
  'Je suis dans le salon', heard={'A': [('dans le salon', 'in the living room')]}))
Q.append(P(3, 'Où allez-vous demain ?', 'Where are you going tomorrow?', {'A': ('au cirque', 'to the circus'), 'B': ('au cinéma', 'to the cinema'), 'C': ('au bowling', 'to the bowling alley'), 'D': ('à la patinoire', 'to the ice rink')},
  'on pourrait aller au cinéma', heard={'B': [('au cinéma', 'to the cinema')]}))
Q.append(P(4, 'Quel bus allez-vous prendre ?', 'Which bus are you going to take?', {'A': ('le 4', 'number 4'), 'B': ('le 5', 'number 5'), 'C': ('le 6', 'number 6'), 'D': ('le 7', 'number 7')},
  'On va prendre le bus numéro 7', heard={'D': [('le bus numéro 7', 'bus number 7')]}))
Q.append(P(5, 'Qu’est-ce que le père de Jacinthe doit acheter ?', 'What does Jacinthe’s father have to buy?', {'A': ('un portefeuille', 'a wallet'), 'B': ('un parapluie', 'an umbrella'), 'C': ('une montre', 'a watch'), 'D': ('un sac à dos', 'a rucksack')},
  'Je dois acheter une nouvelle montre', heard={'C': [('une nouvelle montre', 'a new watch')]}))
Q.append(P(6, 'Il va faire quel temps demain ?', 'What will the weather be like tomorrow?', {'A': ('du brouillard', 'fog'), 'B': ('du soleil', 'sun'), 'C': ('du vent', 'wind'), 'D': ('de la pluie', 'rain')},
  'il va y avoir du brouillard', heard={'A': [('du brouillard', 'fog')]}))
Q.append(P(7, 'Qu’est-ce que la mère de Jacinthe vous demande de faire ?', 'What does Jacinthe’s mother ask you to do?', {'A': ('passer l’aspirateur', 'vacuum'), 'B': ('mettre la table', 'lay the table'), 'C': ('vider le lave-vaisselle', 'empty the dishwasher'), 'D': ('sortir la poubelle', 'take out the bin')},
  'tu peux vider le lave-vaisselle', heard={'C': [('vider le lave-vaisselle', 'empty the dishwasher')]}))
Q.append(P(8, 'Qu’est-ce que Jacinthe a oublié ?', 'What has Jacinthe forgotten?', {'A': ('ses clés', 'her keys'), 'B': ('son écharpe', 'her scarf'), 'C': ('ses gants', 'her gloves'), 'D': ('son téléphone', 'her phone')},
  'j’ai oublié mes clés', heard={'A': [('mes clés', 'my keys')]}))
Q.append(P(9, 'Logement recommandé :', 'Recommended accommodation:', {'A': ('une caravane', 'a caravan'), 'B': ('un chalet', 'a chalet'), 'C': ('un hôtel', 'a hotel'), 'D': ('un appartement', 'a flat')},
  'choisir un de nos chalets', heard={'B': [('un de nos chalets', 'one of our chalets')]}))
Q.append(P(10, 'On organise chaque week-end :', 'Every weekend they organise:', {'A': ('des randonnées', 'hikes'), 'B': ('des promenades à cheval', 'horse rides'), 'C': ('du ski', 'skiing'), 'D': ('des balades à vélo', 'bike rides')},
  'de longues randonnées en montagne', heard={'A': [('de longues randonnées', 'long hikes')]}))
Q.append(P(11, 'Activité proposée le mercredi :', 'Activity offered on Wednesday:', {'A': ('une visite de la ville', 'a visit of the town'), 'B': ('la pêche', 'fishing'), 'C': ('un atelier de peinture', 'a painting workshop'), 'D': ('une visite d’un musée', 'a museum visit')},
  'apprendre à pêcher dans la rivière', heard={'B': [('apprendre à pêcher', 'learn to fish')]}))
Q.append(P(12, 'À la ferme, les enfants peuvent toucher :', 'At the farm, children can touch:', {'A': ('des agneaux', 'lambs'), 'B': ('des vaches', 'cows'), 'C': ('des chèvres', 'goats'), 'D': ('des lapins', 'rabbits')},
  'toucher les petits lapins', heard={'D': [('les petits lapins', 'the little rabbits')]}))
Q.append(P(13, 'À l’entrée du centre, il y a :', 'At the entrance to the centre, there is:', {'A': ('une laverie', 'a launderette'), 'B': ('une boulangerie', 'a bakery'), 'C': ('une pharmacie', 'a pharmacy'), 'D': ('un bureau de poste', 'a post office')},
  'se trouve une pharmacie', heard={'C': [('une pharmacie', 'a pharmacy')]}))
Q.append(P(14, 'Comme produit régional, on peut acheter :', 'As a regional product, you can buy:', {'A': ('des yaourts', 'yoghurts'), 'B': ('du fromage', 'cheese'), 'C': ('un gâteau', 'a cake'), 'D': ('de la confiture', 'jam')},
  'des yaourts nature', heard={'A': [('des yaourts nature', 'plain yoghurts')]}))
LETTER = dict(opts={'A': ('Les parents de Gabriel ont horreur de ça.', 'Gabriel’s parents hate it.'), 'B': ('Ça plaît à toute la famille de Gabriel.', 'The whole family likes it.'),
                    'C': ('C’est ce que préfèrent les copains de Gabriel.', 'It is what Gabriel’s friends like best.'), 'D': ('Gabriel les regarde sur un écran tactile.', 'Gabriel watches them on a touchscreen.'),
                    'E': ('Gabriel regarde ça pendant les vacances.', 'Gabriel watches it on holiday.'), 'F': ('Gabriel en a vu un hier soir.', 'Gabriel saw one last night.')},
  who={'C': 'les jeux', 'A': 'le sport', 'F': 'les feuilletons', 'B': 'les documentaires', 'D': 'les films d’aventure'},
  other=('another programme', 'une autre émission'), all=('the programmes', 'aucune émission'), quote_me=True,
  heard={'C': [('c’est ce qu’ils aiment le plus', 'it’s what they like most')], 'A': [('mon père déteste le sport à la télé et ma mère aussi', 'my father hates sport on TV and my mother too')],
         'F': [('Celui d’hier était très amusant', 'yesterday’s was very funny')], 'B': [('quelque chose qu’on aime tous regarder ensemble', 'something we all like to watch together')], 'D': [('je les télécharge plutôt sur ma tablette', 'I download them onto my tablet')]})
LETTER['who_by_q'] = None
Q.append(LET(15, LETTER['who'], 'tous mes amis trouvent ça super'))
Q.append(LET(16, LETTER['who'], 'mon père déteste le sport à la télé et ma mère aussi'))
Q.append(LET(17, LETTER['who'], 'Celui d’hier était très amusant'))
Q.append(LET(18, LETTER['who'], 'quelque chose qu’on aime tous regarder ensemble'))
Q.append(LET(19, LETTER['who'], 'je les télécharge plutôt sur ma tablette'))
# ---- Amandine
Q.append(T(20, 'La mère d’Amandine est…', 'Amandine’s mother is…', {'A': ('secrétaire.', 'a secretary.'), 'B': ('pompier.', 'a firefighter.'), 'C': ('notaire.', 'a solicitor.')},
  'Ma mère, qui est notaire', x={'A': ('heard', 'Her FATHER is the secretary.', 'C’est son PÈRE qui est secrétaire.', 'Mon père est secrétaire')},
  dx=[('A', 'You will hear “secrétaire”. Check WHO.', 'Vous entendrez « secrétaire ». Vérifiez QUI.', 'Mon père est secrétaire')],
  heard={'C': [('Ma mère, qui est notaire', 'my mother, who is a solicitor')], 'A': [('Mon père est secrétaire', 'my father is a secretary')]}))
Q.append(T(21, 'Maintenant, Amandine joue de la…', 'Now, Amandine plays the…', {'A': ('clarinette.', 'clarinet.'), 'B': ('guitare.', 'guitar.'), 'C': ('batterie.', 'drums.')},
  'Le mien c’est la guitare', x={'A': ('opp', 'She played the clarinet BEFORE, but stopped.', 'Elle jouait de la clarinette AVANT, mais elle a arrêté.', 'Avant, je jouais de la clarinette')},
  dx=[('A', 'You will hear “la clarinette”. Listen to “Avant…”.', 'Vous entendrez « la clarinette ». Écoutez « Avant… ».', 'Avant, je jouais de la clarinette')],
  heard={'B': [('Le mien c’est la guitare', 'mine is the guitar')], 'A': [('Avant, je jouais de la clarinette', 'before, I played the clarinet')]}))
Q.append(T(22, 'Le thème préféré des chansons d’Amandine et Claire est…', 'The favourite theme of Amandine and Claire’s songs is…', {'A': ('l’amour.', 'love.'), 'B': ('les amis.', 'friends.'), 'C': ('l’environnement.', 'the environment.')},
  'Notre thème préféré c’est l’écologie', x={'A': ('opp', 'They AVOID love songs: too ordinary.', 'Elles ÉVITENT les chansons d’amour : trop banal.', 'thème de l’amour, c’est trop banal')},
  dx=[('A', 'You will hear “l’amour”. Listen to “Nous évitons…”.', 'Vous entendrez « l’amour ». Écoutez « Nous évitons… ».', 'thème de l’amour, c’est trop banal')],
  heard={'C': [('Notre thème préféré c’est l’écologie', 'our favourite theme is ecology')], 'A': [('thème de l’amour, c’est trop banal', 'the theme of love, it’s too ordinary')]}))
Q.append(T(23, 'Amandine a appris à chanter…', 'Amandine learned to sing…', {'A': ('sur internet.', 'on the internet.'), 'B': ('avec un prof.', 'with a teacher.'), 'C': ('il y a trois ans.', 'three years ago.')},
  'j’ai simplement cherché en ligne toutes les techniques du chant', x={'B': ('opp', 'She NEVER took lessons with a teacher.', 'Elle N’a JAMAIS pris de cours avec un professeur.', 'je n’ai jamais pris de cours avec un professeur')},
  dx=[('B', 'You will hear “un professeur”. Listen to “je n’ai jamais…”.', 'Vous entendrez « un professeur ». Écoutez « je n’ai jamais… ».', 'je n’ai jamais pris de cours avec un professeur')],
  heard={'A': [('cherché en ligne toutes les techniques du chant', 'looked online for all the singing techniques')], 'B': [('je n’ai jamais pris de cours avec un professeur', 'I never took lessons with a teacher')]}))
Q.append(T(24, 'Comme caractère, Amandine est…', 'As a character, Amandine is…', {'A': ('nerveuse.', 'nervous.'), 'B': ('joyeuse.', 'cheerful.'), 'C': ('douce.', 'gentle.')},
  'on aime rire toutes les deux', x={'C': ('heard', 'It is her SISTER who is gentler.', 'C’est sa SŒUR qui est plus douce.', 'ma sœur est plus douce que moi')},
  dx=[('C', 'You will hear “douce”. Check WHO.', 'Vous entendrez « douce ». Vérifiez QUI.', 'ma sœur est plus douce que moi')],
  heard={'B': [('on aime rire toutes les deux', 'we both like to laugh')], 'C': [('ma sœur est plus douce que moi', 'my sister is gentler than me')]}))
# ---- Claire
Q.append(T(25, 'Claire dit que son rôle est … les chansons.', 'Claire says her role is … the songs.', {'A': ('d’enregistrer', 'to record'), 'B': ('de choisir', 'to choose'), 'C': ('d’écrire', 'to write')},
  'c’est moi qui écris nos chansons', x={'A': ('heard', 'It is AMANDINE who does the recording.', 'C’est AMANDINE qui s’occupe de l’enregistrement.', 'Amandine s’occupe de l’enregistrement')},
  dx=[('A', 'You will hear “l’enregistrement”. Check WHO.', 'Vous entendrez « l’enregistrement ». Vérifiez QUI.', 'Amandine s’occupe de l’enregistrement')],
  heard={'C': [('c’est moi qui écris nos chansons', 'I’m the one who writes our songs')], 'A': [('Amandine s’occupe de l’enregistrement', 'Amandine takes care of the recording')]}))
Q.append(T(26, 'Quand Claire est sur scène, elle préfère être…', 'When Claire is on stage, she prefers to be…', {'A': ('originale.', 'original.'), 'B': ('drôle.', 'funny.'), 'C': ('décontractée.', 'relaxed.')},
  'être à l’aise… parfois on est même pieds nus sur scène', x={'A': ('opp', 'Other singers want to be original, but THEY just want to be comfortable.', 'D’autres chanteurs veulent être originaux, mais ELLES veulent juste être à l’aise.', 'veulent être originaux mais nous')},
  dx=[('A', 'You will hear “originaux”. Listen to “mais nous…”.', 'Vous entendrez « originaux ». Écoutez « mais nous… ».', 'veulent être originaux mais nous')],
  heard={'C': [('être à l’aise… parfois on est même pieds nus sur scène', 'to be at ease… sometimes we are even barefoot on stage')], 'A': [('veulent être originaux mais nous', 'want to be original but we')]}))
Q.append(T(27, 'En concert, Claire met rarement…', 'At concerts, Claire rarely wears…', {'A': ('du maquillage.', 'make-up.'), 'B': ('un chapeau.', 'a hat.'), 'C': ('un collier.', 'a necklace.')},
  'on ne se maquille presque jamais', x={'C': ('opp', 'She ALWAYS wears her necklace.', 'Elle porte TOUJOURS son collier.', 'je porte toujours')},
  dx=[('C', 'You will hear “le collier”. Listen to “toujours”.', 'Vous entendrez « le collier ». Écoutez « toujours ».', 'je porte toujours')],
  heard={'A': [('on ne se maquille presque jamais', 'we almost never wear make-up')], 'C': [('je porte toujours', 'I always wear')]}))
Q.append(T(28, 'Quelquefois, Claire et sa sœur chantent…', 'Sometimes, Claire and her sister sing…', {'A': ('sans instrument de musique.', 'without a musical instrument.'), 'B': ('dans des cafés.', 'in cafés.'), 'C': ('avec des passants.', 'with passers-by.')},
  'on s’arrête pour chanter avec des gens qu’on rencontre dans la rue', x={'A': ('opp', 'They walk around WITH their instruments.', 'Elles se promènent AVEC leurs instruments.', 'avec nos instruments de')},
  dx=[('A', 'You will hear “instruments de musique”. Listen to “avec”.', 'Vous entendrez « instruments de musique ». Écoutez « avec ».', 'avec nos instruments de')],
  heard={'C': [('on s’arrête pour chanter avec des gens qu’on rencontre dans la rue', 'we stop to sing with people we meet in the street')], 'A': [('avec nos instruments de', 'with our instruments')]}))
# ---- Noémie
Q.append(T(29, 'Quand Noémie a commencé le rugby…', 'When Noémie started rugby…', {'A': ('il y avait peu de joueuses.', 'there were few women players.'), 'B': ('elle se blessait souvent.', 'she often got injured.'), 'C': ('elle jouait seulement à Madagascar.', 'she only played in Madagascar.'), 'D': ('il y avait plusieurs équipes mixtes.', 'there were several mixed teams.')},
  'il était très difficile de trouver des joueuses', x={'C': ('opp', 'She only went to Madagascar SOMETIMES to find other clubs.', 'Elle allait à Madagascar seulement PARFOIS pour trouver d’autres clubs.', 'parfois aller à l’île de Madagascar pour trouver'), 'D': ('heard', 'There are several teams NOW, and they are women’s teams, not mixed.', 'Il y a plusieurs équipes MAINTENANT, et elles sont féminines, pas mixtes.', 'Je joue dans une équipe féminine locale')},
  dx=[('C', 'You will hear “Madagascar”. Listen to “parfois”.', 'Vous entendrez « Madagascar ». Écoutez « parfois ».', 'parfois aller à l’île de Madagascar pour trouver'), ('D', 'You will hear “plusieurs”. Check the type of team.', 'Vous entendrez « plusieurs ». Vérifiez le type d’équipe.', 'Je joue dans une équipe féminine locale')],
  heard={'A': [('il était très difficile de trouver des joueuses', 'it was very difficult to find players')], 'C': [('parfois aller à l’île de Madagascar pour trouver', 'sometimes go to the island of Madagascar to find')], 'D': [('Je joue dans une équipe féminine locale', 'I play in a local women’s team')]}))
Q.append(T(30, 'Pourquoi Noémie a-t-elle choisi le rugby ?', 'Why did Noémie choose rugby?', {'A': ('Son père pratiquait ce sport.', 'Her father played this sport.'), 'B': ('Son amie l’avait persuadée de jouer.', 'Her friend had persuaded her to play.'), 'C': ('Elle voulait faire comme son frère.', 'She wanted to do as her brother did.'), 'D': ('C’était une activité proposée à l’école.', 'It was an activity offered at school.')},
  'Au collège, j’ai dû choisir quatre activités sportives', x={'A': ('heard', 'She only WATCHED matches with her father.', 'Elle ASSISTAIT seulement à des matchs avec son père.', 'j’avais uniquement assisté à des matchs de rugby avec mon père'), 'B': ('heard', 'She enjoyed learning with her friends, but did not follow them.', 'Elle a aimé apprendre avec ses amies, mais ne les a pas suivies.', 'apprendre ce sport avec mes amies')},
  dx=[('A', 'You will hear “mon père”. Listen to “uniquement assisté”.', 'Vous entendrez « mon père ». Écoutez « uniquement assisté ».', 'j’avais uniquement assisté à des matchs de rugby avec mon père'), ('B', 'You will hear “mes amies”. Was it their idea?', 'Vous entendrez « mes amies ». Était-ce leur idée ?', 'apprendre ce sport avec mes amies')],
  heard={'D': [('Au collège, j’ai dû choisir quatre activités sportives', 'at school, I had to choose four sports activities')], 'A': [('j’avais uniquement assisté à des matchs de rugby avec mon père', 'I had only watched rugby matches with my father')], 'B': [('apprendre ce sport avec mes amies', 'learn this sport with my friends')]}))
Q.append(T(31, 'Qu’est-ce que Noémie a apprécié le plus à Paris ?', 'What did Noémie enjoy most in Paris?', {'A': ('Les gens étaient très accueillants.', 'The people were very welcoming.'), 'B': ('Son équipe a gagné le match.', 'Her team won the match.'), 'C': ('Elle y a très bien mangé.', 'She ate very well there.'), 'D': ('Elle a pu visiter plein de monuments.', 'She was able to visit lots of monuments.')},
  'ce qui était encore mieux, c’est qu’on a aussi gagné la médaille d’or', x={'A': ('opp', 'The welcome was good, but winning was “even better”.', 'L’accueil était bon, mais gagner était « encore mieux ».', 'a été bien accueillie par les')},
  dx=[('A', 'You will hear “bien accueillie”. Listen to “encore mieux”.', 'Vous entendrez « bien accueillie ». Écoutez « encore mieux ».', 'a été bien accueillie par les')],
  heard={'B': [('ce qui était encore mieux, c’est qu’on a aussi gagné la médaille d’or', 'what was even better is that we also won the gold medal')], 'A': [('a été bien accueillie par les', 'was warmly welcomed by the')]}))
Q.append(T(32, 'Quel problème le club de Noémie a-t-il actuellement ?', 'What problem does Noémie’s club currently have?', {'A': ('Le club a besoin d’argent.', 'The club needs money.'), 'B': ('Les supporters sont découragés.', 'The supporters are discouraged.'), 'C': ('Le club doit trouver une entraîneuse.', 'The club has to find a coach.'), 'D': ('Les joueuses manquent de concentration.', 'The players lack concentration.')},
  'on est en train de chercher une nouvelle entraîneuse', x={'B': ('opp', 'The supporters keep ENCOURAGING them.', 'Les supporters continuent à les ENCOURAGER.', 'Heureusement, nos supporters continuent'), 'D': ('opp', 'They try to stay fit and concentrated.', 'Elles essaient de rester en forme et concentrées.', 'on essaye de rester en forme et concentré')},
  dx=[('B', 'You will hear “nos supporters”. Listen to “Heureusement…”.', 'Vous entendrez « nos supporters ». Écoutez « Heureusement… ».', 'Heureusement, nos supporters continuent'), ('D', 'You will hear “concentré”. Listen to “on essaye de…”.', 'Vous entendrez « concentré ». Écoutez « on essaye de… ».', 'on essaye de rester en forme et concentré')],
  heard={'C': [('on est en train de chercher une nouvelle entraîneuse', 'we are in the process of looking for a new coach')], 'B': [('Heureusement, nos supporters continuent', 'fortunately, our supporters continue')], 'D': [('on essaye de rester en forme et concentré', 'we try to stay fit and focused')]}))
Q.append(T(33, 'Noémie montre à ses élèves comment…', 'Noémie shows her pupils how to…', {'A': ('être curieux.', 'be curious.'), 'B': ('jouer au rugby.', 'play rugby.'), 'C': ('faire des vidéos.', 'make videos.'), 'D': ('travailler ensemble.', 'work together.')},
  'On a besoin de s’aider les uns les autres', x={'B': ('opp', 'She does NOT teach them to play rugby.', 'Elle NE leur apprend PAS à jouer au rugby.', 'je ne leur apprends pas à jouer au rugby'), 'C': ('heard', 'She SHOWS videos of her matches; she does not teach making them.', 'Elle MONTRE des vidéos de ses matchs ; elle n’apprend pas à en faire.', 'Je montre souvent des vidéos de mes matchs')},
  dx=[('B', 'You will hear “jouer au rugby”. Listen to “je ne leur apprends pas”.', 'Vous entendrez « jouer au rugby ». Écoutez « je ne leur apprends pas ».', 'je ne leur apprends pas à jouer au rugby'), ('C', 'You will hear “des vidéos”. Listen to “Je montre”.', 'Vous entendrez « des vidéos ». Écoutez « Je montre ».', 'Je montre souvent des vidéos de mes matchs')],
  heard={'D': [('On a besoin de s’aider les uns les autres', 'we need to help each other')], 'B': [('je ne leur apprends pas à jouer au rugby', 'I don’t teach them to play rugby')], 'C': [('Je montre souvent des vidéos de mes matchs', 'I often show videos of my matches')]}))
Q.append(T(34, 'Comment était Noémie avant de jouer au rugby ?', 'What was Noémie like before playing rugby?', {'A': ('plutôt timide', 'rather shy'), 'B': ('moins énergique', 'less energetic'), 'C': ('très égoïste', 'very selfish'), 'D': ('plus calme', 'calmer')},
  'je n’écoutais jamais les autres, je pensais seulement', x={'B': ('opp', 'She had TOO MUCH energy.', 'Elle avait TROP d’énergie.', 'j’avais trop d’énergie'), 'D': ('opp', 'Rugby made her calmer AFTER.', 'Le rugby l’a rendue plus calme APRÈS.', 'Le rugby m’a rendue beaucoup plus calme')},
  dx=[('B', 'You will hear “énergie”. Listen to “trop”.', 'Vous entendrez « énergie ». Écoutez « trop ».', 'j’avais trop d’énergie'), ('D', 'You will hear “calme”. Is it before or after rugby?', 'Vous entendrez « calme ». Est-ce avant ou après le rugby ?', 'Le rugby m’a rendue beaucoup plus calme')],
  heard={'C': [('je n’écoutais jamais les autres, je pensais seulement', 'I never listened to others, I only thought')], 'B': [('j’avais trop d’énergie', 'I had too much energy')], 'D': [('Le rugby m’a rendue beaucoup plus calme', 'rugby made me much calmer')]}))
# ---- Ulysse
Q.append(TWO(35, {'A': ('Ulysse s’intéresse peu à la mode.', 'Ulysse is not very interested in fashion.'), 'B': ('Ulysse paye 50 euros par mois pour louer des vêtements.', 'Ulysse pays €50 a month to rent clothes.'),
  'C': ('Ulysse peut garder les vêtements aussi longtemps qu’il veut.', 'Ulysse can keep the clothes as long as he wants.'), 'D': ('Pour changer de vêtements, Ulysse doit retourner à la boutique.', 'To change clothes, Ulysse must go back to the shop.'),
  'E': ('Ulysse doit nettoyer les vêtements avant de les rendre.', 'Ulysse must clean the clothes before returning them.')},
  ['En payant 50 euros', 'je rapporte ceux que j’ai déjà loués'],
  x={'A': ('opp', 'He is VERY interested in fashion.', 'Il s’intéresse ÉNORMÉMENT à la mode.', 'ça m’intéresse énormément'), 'C': ('opp', 'He can keep them three weeks MAXIMUM.', 'Il peut les garder trois semaines AU MAXIMUM.', 'Je peux les garder trois semaines'), 'E': ('opp', 'The SHOP takes care of cleaning.', 'C’est la BOUTIQUE qui s’occupe du nettoyage.', 'qui s’occupe du nettoyage des vêtements')},
  dx=[('C', 'You will hear “les garder”. Listen to “maximum”.', 'Vous entendrez « les garder ». Écoutez « maximum ».', 'Je peux les garder trois semaines'), ('E', 'You will hear “nettoyage”. Check WHO does it.', 'Vous entendrez « nettoyage ». Vérifiez QUI le fait.', 'qui s’occupe du nettoyage des vêtements')],
  heard={'B': [('En payant 50 euros', 'by paying 50 euros')], 'D': [('je rapporte ceux que j’ai déjà loués', 'I take back the ones I’ve already rented')],
         'A': [('ça m’intéresse énormément', 'it interests me enormously')], 'C': [('Je peux les garder trois semaines', 'I can keep them three weeks')], 'E': [('qui s’occupe du nettoyage des vêtements', 'who takes care of cleaning the clothes')]}))
Q.append(TWO(36, {'A': ('Avant, Ulysse laissait ses costumes dans son armoire.', 'Before, Ulysse left his suits in his wardrobe.'), 'B': ('Ulysse voudrait faire encore plus d’économies.', 'Ulysse would like to save even more money.'),
  'C': ('Julie choisit une robe chaque jeudi pour son travail.', 'Julie chooses a dress every Thursday for work.'), 'D': ('Ulysse emprunte aussi des accessoires.', 'Ulysse also borrows accessories.'),
  'E': ('Une fois, Ulysse a loué du matériel de camping.', 'Once, Ulysse rented camping equipment.')},
  ['avant j’achetais plein de costumes mais je les mettais rarement', 'même une tente pour mes vacances'],
  x={'C': ('opp', 'Julie’s dress is for her weekend OUTINGS, not work.', 'La robe de Julie est pour ses SORTIES du week-end, pas le travail.', 'qui y passe chaque jeudi prendre une robe pour ses'), 'D': ('opp', 'He NEVER needs accessories.', 'Il n’en a JAMAIS besoin.', 'des accessoires, mais je n’en ai jamais besoin')},
  dx=[('C', 'You will hear “chaque jeudi”. Listen to what the dress is for.', 'Vous entendrez « chaque jeudi ». Écoutez pour quoi est la robe.', 'qui y passe chaque jeudi prendre une robe pour ses'), ('D', 'You will hear “des accessoires”. Listen to “jamais besoin”.', 'Vous entendrez « des accessoires ». Écoutez « jamais besoin ».', 'des accessoires, mais je n’en ai jamais besoin')],
  heard={'A': [('avant j’achetais plein de costumes mais je les mettais rarement', 'before, I bought lots of suits but rarely wore them')], 'E': [('même une tente pour mes vacances', 'even a tent for my holidays')],
         'C': [('qui y passe chaque jeudi prendre une robe pour ses', 'who goes there every Thursday to take a dress for her')], 'D': [('des accessoires, mais je n’en ai jamais besoin', 'accessories, but I never need any')]}))
Q.append(TWO(37, {'A': ('Sur les réseaux sociaux, Ulysse s’habille toujours différemment.', 'On social media, Ulysse always dresses differently.'), 'B': ('La location de vêtements devient plus populaire.', 'Clothes rental is becoming more popular.'),
  'C': ('Ulysse veut acheter moins de choses.', 'Ulysse wants to buy fewer things.'), 'D': ('Ulysse préfère la laine au coton.', 'Ulysse prefers wool to cotton.'),
  'E': ('Ulysse voudrait découvrir une autre forme de recyclage.', 'Ulysse would like to discover another form of recycling.')},
  ['ce système de location a de plus en plus de succès', 'il est aussi important de faire moins d’achats'],
  x={'A': ('opp', 'It is MANY YOUNG PEOPLE who hate looking the same in photos; Ulysse disagrees.', 'Ce sont BEAUCOUP DE JEUNES qui détestent être habillés pareil ; Ulysse n’est pas de cet avis.', 'je ne suis pas de cet avis'), 'D': ('opp', 'We should ALL use LESS wool and cotton.', 'On doit TOUS utiliser MOINS de laine et de coton.', 'moins de laine et de coton'), 'E': ('opp', 'He HAS ALREADY discovered a new form of recycling.', 'Il a DÉJÀ découvert une nouvelle forme de recyclage.', 'j’ai découvert une nouvelle forme de')},
  dx=[('A', 'You will hear “les réseaux sociaux”. Listen to “je ne suis pas de cet avis”.', 'Vous entendrez « les réseaux sociaux ». Écoutez « je ne suis pas de cet avis ».', 'je ne suis pas de cet avis'), ('E', 'You will hear “recyclage”. Listen to the tense of “découvert”.', 'Vous entendrez « recyclage ». Écoutez le temps de « découvert ».', 'j’ai découvert une nouvelle forme de')],
  heard={'B': [('ce système de location a de plus en plus de succès', 'this rental system is more and more successful')], 'C': [('il est aussi important de faire moins d’achats', 'it is also important to buy less')],
         'A': [('je ne suis pas de cet avis', 'I don’t share that opinion')], 'D': [('moins de laine et de coton', 'less wool and cotton')], 'E': [('j’ai découvert une nouvelle forme de', 'I have discovered a new form of')]}))
