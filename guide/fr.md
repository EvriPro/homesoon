# À quoi sert HomeSoon

HomeSoon aide les personnes perdues dans leur chantier de construction ou de rénovation. Il organise le travail à leur place et recale tout seul le planning quand elles prennent du retard.

HomeSoon répond à ces questions, chacune sur son propre écran :

| Question | Où on trouve la réponse |
|---|---|
| Qu’est-ce que je fais maintenant ? | SoonAi, l’accueil du chantier |
| Qu’est-ce qu’on fait cette semaine, et qui fait quoi ? | Ma semaine |
| On en est où, pièce par pièce ? | Pièces |
| Combien ça coûte, et quand payer ? | Budget |
| Quand aura-t-on fini ? | Ma semaine, carte « Objectif » |
| Qu’y a-t-il dans ma maison ? | Ma maison, le carnet de la maison |

Principes de conception :

- **Une question par écran.** Ce qui ne sert pas la question de l’écran n’y figure pas.
- **Rien à planifier à la main.** On liste les tâches et les heures de chacun ; HomeSoon place tout sur le calendrier.
- **Pas de culpabilité.** Un retard décale la date de fin, expliqué en clair, sans liste rouge de tâches en retard.
- **Rien à configurer pour commencer.** Des listes de tâches toutes prêtes par type de pièce, et des valeurs par défaut sensées.
- **Le téléphone d’abord.** Grandes cases, actions à portée de pouce.
- **SoonAi propose, tu décides.** L’assistant ne change rien sans ton accord, et tout reste annulable.

HomeSoon se partage : plusieurs personnes d’un même foyer (par exemple un couple) travaillent sur les mêmes chantiers, et chacun voit les changements de l’autre en direct.

# Concepts

Un chantier contient des pièces ; chaque pièce contient ses tâches et ses achats ; le planning place les tâches dans le temps selon les heures des personnes.

## Le cadre et le contenu

| Famille | Ce que c’est | Comment ça vit |
|---|---|---|
| Le cadre | Chantiers, pièces, Homies et leurs heures, étapes : où, avec qui, dans quel ordre | Réglé au début (guide « Nouveau chantier »), rarement modifié ; les Homies et leurs heures sont communs à tous les chantiers |
| Le contenu | Tâches, achats, et le lien « cette tâche attend ces fournitures » : ce qu’il y a à faire et à acheter | Bouge tous les jours : fait, commandé, reçu, payé, décalé |

Les **Homies**, ce sont les personnes qui travaillent sur les chantiers, toi compris : « Tes Homies », « + Un Homie ». Un artisan n’est pas un Homie : il se choisit dans les tâches qu’il fait et ne prend pas leurs heures.

Tout le reste est **calculé** par HomeSoon, jamais saisi à part : le planning, la date de fin, le budget probable, « à commander avant le … », ce qui attend l’argent, et le carnet Ma maison.

- **Chantier** : un projet de travaux (« Maison », « Garage »). Chaque chantier a ses pièces, ses étapes et son budget. Un chantier terminé est rangé dans les archives.
- **Pièce** : le repère principal. Son ordre compte : le planning traite les pièces dans cet ordre.
- **Tâche** : une chose à faire, avec une durée estimée « au moins / au plus » en heures. Sans durée, elle compte 2 h « à estimer ».
- **Achat** : une fourniture ou un équipement. Il peut être nécessaire **pour** une ou plusieurs tâches : tant qu’il n’est ni reçu ni commandé avec une date de livraison, ces tâches attendent.
- **Homie** : quelqu’un qui travaille sur tes chantiers, avec ses heures possibles pour chaque jour de la semaine. Ses heures sont partagées entre tous les chantiers.
- **Planning** : calculé par HomeSoon, jamais saisi. Voir « Comment le planning est calculé ».

## Les reconnaître à l’écran

Chaque concept a une seule pastille, la même sur tous les écrans, et un clic mène toujours à ce qu’elle désigne.

| Concept | Pastille | Un clic… |
|---|---|---|
| Pièce | son icône (une marmite pour la cuisine, un canapé pour le salon…) | ouvre la pièce |
| Achat | icône chariot, contour ambre en pointillés (vert une fois reçu) | ouvre la fiche de l’achat |
| Homie | rond de sa couleur avec ses initiales | ouvre ses heures |
| Tâche | pastille carrée | ouvre la fiche de la tâche |

Le lien « cet achat est nécessaire pour cette tâche » est marqué par un cadenas : fermé tant que l’achat n’est pas reçu, ouvert ensuite.

# Navigation

HomeSoon se lit de haut en bas : Mes chantiers, puis le chantier, puis la page du chantier.

**Premier lancement** : sans chantier, l’accueil affiche « Bienvenue dans HomeSoon » avec le bouton « + Créer mon chantier ».

**Créer un chantier** : « + Nouveau chantier » (ou « + Créer mon chantier ») ouvre un guide en 5 étapes, avec une barre de progression ; chaque étape peut être passée, « Retour » revient en arrière, × ferme le guide sans rien perdre.

1. **Ton chantier** : son nom.
2. **Tes Homies : qui travaille, et combien de temps ?** : chaque personne avec ses heures par jour en semaine et le week-end. Ces heures valent pour tous les chantiers.
3. **Tes pièces** : « + Ajouter une pièce » ouvre la fenêtre « Nouvelle pièce » (modèles et questions).
4. **Ton budget** : l’estimation d’après les pièces (marge comprise), puis plafond, argent disponible et rentrées par mois, facultatifs.
5. **Comment ça marche, au quotidien** : les boutons de Ma semaine, les fournitures, le planning qui se recalcule, et SoonAi. Une case cochée propose de recevoir **ton programme chaque matin** en notification. « C’est parti » mène à SoonAi.

![Barre du haut : logo, onglets du chantier et Mon compte](img/barre.jpg)

- **Barre du haut** : le logo « HomeSoon » (retour à Mes chantiers), les cinq onglets du chantier, et **Mon compte** à droite (rond avec ton initiale).
- **Onglets du chantier**, dans cet ordre : **SoonAi** · **Ma semaine** · **Pièces** · **Budget** · **Réglages**. L’onglet actif est souligné. Ouvrir un chantier mène sur **SoonAi**.
- **Sur téléphone**, les onglets forment une barre fixe en bas de l’écran, avec des icônes ; le bouton principal devient un bouton rond « + » au-dessus de la barre, sous la mascotte SoonAi. Les fenêtres montent du bas avec une poignée : on les ferme en les glissant vers le bas.
- **Sous la barre** : le bouton principal de la page, puis le fil d’Ariane « Mes chantiers / Maison · Garage » : un toucher sur un nom passe d’un chantier à l’autre.
- **Choix visibles** : un menu de 2 à 5 choix courts s’affiche en pastilles (personne d’une tâche, statut d’un achat…). Sur téléphone, un menu plus long s’ouvre en panneau depuis le bas.
- **Boutons** : chaque action a son bouton, avec une icône et un mot. La même icône veut toujours dire la même chose (un camion : commandé, un crayon : changer, une étiquette : un prix).

| Page | Bouton principal |
|---|---|
| Mes chantiers | + Nouveau chantier |
| Ma semaine | + Nouvelle tâche |
| Pièces (vue d’ensemble) | + Nouvelle pièce |
| Une pièce ouverte | + Nouvelle tâche (dans cette pièce) |
| Budget | + Nouvel achat |

**Mon compte** : adresse de connexion, état d’enregistrement, « Exporter (CSV) », « Changer de mot de passe », « Mon foyer » (qui en fait partie, inviter quelqu’un, quitter le foyer), « À propos de HomeSoon », « Infos légales et confidentialité », « Se déconnecter » et « Supprimer mon compte ».

**Mes chantiers** (page d’accueil) : une carte par chantier en cours avec sa date de fin estimée, la carte **Ma maison**, les sept prochains jours tous chantiers confondus, et les points à surveiller. Les chantiers terminés sont regroupés en bas. « Changer l’ordre » fait apparaître ↑ ↓ sur chaque carte, pour régler la priorité des chantiers ; « Terminé » les range.

**Tes Homies** (sur Mes chantiers) : chaque Homie avec ses heures par semaine et les absences à venir. « Leurs heures » ouvre la fenêtre des Homies (heures en semaine / le week-end, jour par jour si besoin, absences et exceptions) ; « Une absence ? » l’ouvre avec une ligne prête pour aujourd’hui à 0 h ; « Inviter » ouvre « Mon foyer ».

![Mes chantiers : les chantiers, la carte Ma maison, les sept prochains jours et tes Homies](img/accueil.jpg)

# SoonAi, l’accueil du chantier

Quand on ouvre un chantier, on arrive sur **SoonAi** : la mascotte au centre, une bulle qui résume la situation, et devant elle des **cartes**. C’est la réponse à « qu’est-ce que je fais maintenant ? ».

::: {.phones}
![Les cartes du jour](img/tel-soonai-accueil.jpg)

![Une demande : les propositions de SoonAi](img/tel-soonai-propositions.jpg)

![« Garder » ou « Tout écarter »](img/tel-soonai-garder.jpg)
:::

## Les cartes du jour

Sans demande, SoonAi pose les cartes du jour. Elles sont calculées par HomeSoon, sans intelligence artificielle, et n’écrivent rien tant qu’on ne touche pas un bouton :

- **la prochaine tâche**, avec « C’est fait » et « Pas maintenant » ;
- **les commandes urgentes** (« À commander, en retard »), avec « C’est commandé » et « Je l’ai déjà », et la tâche pour laquelle il faut l’achat ;
- **un retard**, quand la date de fin a reculé ;
- **l’artisan de la semaine**, quand un artisan est prévu ;
- **le budget dépassé**, quand le budget probable passe le plafond.

Dans un chantier vide, les cartes proposent d’ajouter des pièces et de régler les heures des Homies.

## Demander quelque chose à SoonAi

Sous la mascotte, le champ **« Que veux-tu faire ? »** : on écrit ce qu’on veut (« Refaire la salle de bain », « On part en vacances la semaine prochaine »), puis ➤. Le bouton appareil photo envoie une **photo** (une fissure, une tache d’humidité, un raccord douteux) : SoonAi dit ce qu’il voit et propose quoi faire.

**À voix haute** : le **micro**, à côté de ➤, permet de parler au lieu d’écrire, pratique avec les mains sales. On le touche (il devient rouge), on parle (« Ajoute 3 sacs de colle à la liste »), et la phrase part toute seule. Une question posée à voix haute reçoit sa **réponse lue à voix haute** ; toucher le micro pendant la lecture l’arrête. La première fois, le téléphone demande l’accès au micro. Il faut Internet, et le micro n’apparaît pas sur les navigateurs qui ne savent pas faire la dictée (Firefox).

Trois **idées toutes prêtes** sont proposées juste dessous, chacune sur son bouton : **« Mon bilan »** (le bilan de ta semaine), **« Un retard ? »** (que faire quand on a pris du retard) et **« Quoi commander ? »**.

Quand ta question porte sur une pièce, une tâche, un achat ou le budget, SoonAi **ouvre le bon écran** et entoure ce dont il parle. La conversation continue en petit en bas de l’écran : « ← Revenir » ramène où tu étais, « Continuer avec SoonAi » rouvre la discussion.

## Les propositions à cocher

SoonAi répond en quelques phrases dans sa bulle, puis pose ses **propositions en cartes cochées** : nouvelle tâche (avec sa pièce, sa durée et ce qu’il faut acheter, prix indicatif compris), modification, fourniture, statut d’un achat, heures… Chaque carte dit pourquoi.

- On **décoche** ce qu’on ne veut pas.
- **« Garder ces N tâches »** applique seulement les cartes cochées. « Annuler » est proposé juste après, et remet tout comme avant.
- **« Tout écarter »** revient aux cartes du jour sans rien écrire.
- Rien n’est changé tant qu’on ne clique pas. SoonAi ne supprime jamais rien.

**« Signaler cette réponse »**, sous chaque réponse, envoie la question et la réponse pour qu’elles soient relues, si quelque chose semble faux ou déplacé.

La page SoonAi et la fenêtre SoonAi des autres pages partagent la même conversation.

# Ma semaine

« Ma semaine » dit quoi faire cette semaine, quand le chantier sera fini, et quoi acheter. La page est en trois zones, de haut en bas :

- **À ton attention** : ce qui demande quelque chose de ta part, surtout les achats à commander ;
- **C’est prévu** : ta prochaine étape, l’objectif, les pièces et le planning ;
- **En attente** : ce qui ne peut pas encore commencer. Rien à faire ici.

![Ma semaine : « À ton attention » en haut, puis « C’est prévu »](img/semaine.jpg)

## À ton attention

- **À commander** : chaque achat qui bloque une tâche, avec sa date limite de commande et les tâches qu’il permet de faire. **C’est commandé** demande la date de livraison et montre les tâches qui entrent dans le planning ; **Je l’ai déjà** le marque comme reçu.
- **En retard de livraison** : un achat commandé dont la date est passée.
- **À surveiller** : replié sur une ligne, un clic l’ouvre. On y trouve les tâches « à estimer » (comptées 2 h), les retards et les livraisons tardives. Chaque ligne ouvre la tâche concernée.

![À surveiller, ouvert](img/surveiller.jpg)

## Ta prochaine étape

- Affiche **une seule tâche** en grand : la première prévue au planning, avec sa pièce, son jour, sa durée et sa personne.
- Les boutons **Tout le monde / Léa / Tom** (une pastille par Homie) choisissent pour qui on regarde. Le choix est retenu sur l’appareil.
- **C’est fait** : coche la tâche. HomeSoon peut demander « Combien de temps ça a pris ? » pour affiner les prochaines estimations (« Je ne sais pas » passe).
- **Pas maintenant** : repousse la tâche au jour suivant ; le planning se recale.
- **C’est bloqué** : ouvre la fiche sur « Ce qu’il faut acheter », pour noter ce qui manque.
- **Comment s’y prendre ?** déplie « La méthode » et « Piège classique ».
- **Et après** : les tâches suivantes, une par ligne avec leur pièce et leur jour, repliées sur une ligne.

## Objectif

- Un **anneau** montre la part du travail déjà faite.
- **Fin des travaux** : la date estimée, recalculée en permanence, et « dans N jours ». Elle s’appelle **« Fin de ce qui est prévu »** tant que des tâches attendent un achat, car elles n’y sont pas comptées. Le ⓘ fait expliquer à SoonAi pourquoi cette date.
- **Heures, budget et 7 jours** (replié) : le travail (heures faites sur le total), le budget (payé sur prévu) et les heures prévues cette semaine.
- **Quand la date a reculé**, une petite note de SoonAi le dit (« La date a reculé de 4 jours. Pourquoi ? ») avec **Je rattrape**, qui propose une journée de rattrapage à ajuster, et **OK**, qui masque la note tant que la date ne bouge plus.
- Les tâches bloquées par un achat sont signalées dessous, avec leur nombre et le bouton « Voir « En attente » ».

## Où en sont les pièces

Une carte par pièce : barre d’avancement, pourcentage du travail fait et date « prête vers le … », ou « terminée ». Un clic ouvre la pièce.

## Planning

- Une ligne par Homie (et une ligne « Artisan » si besoin), une colonne par jour ; chaque tâche est une barre qui peut s’étaler sur plusieurs jours, de la couleur de la personne. Une tâche en retard a un liseré rouge, une tâche à **jour fixé** un contour foncé, une tâche faite est grisée et barrée.
- En haut de chaque jour : heures prévues sur heures possibles, avec une jauge. Un chariot marque une livraison prévue ce jour-là.
- ‹ Aujourd’hui › pour changer de période ; **Semaine / 2 semaines / Mois**.
- **Cliquer sur une barre** ouvre la tâche. **Glisser une barre** (à la souris, ou appui long puis glisser au doigt) la déplace vers un autre jour ou une autre personne ; « Annuler » est proposé. **Cliquer sur une case vide** crée une tâche pour ce jour et cette personne.
- Le travail prévu dans un autre chantier apparaît en gris hachuré.
- **Tâches sans personne désignée** : HomeSoon les place chez celui qui a le plus de temps libre et les montre en pointillés. **« Choisir qui »** ouvre une fenêtre qui les liste toutes, avec la proposition de HomeSoon déjà choisie.

- **Couleurs et mode d’emploi du planning**, sous le planning, déplie la légende et les gestes utiles.

![Le planning sur une semaine, une ligne par Homie](img/planning.jpg)

## En attente

- **Pas encore planifié** : les tâches qui attendent un achat pas encore commandé, regroupées par achat. Elles entrent dans le planning dès que l’achat est commandé.
- **Commandé, en route** : les achats commandés, avec leur pièce, leur date de livraison et la tâche pour laquelle il les faut. Un clic sur « Commandé » fait passer l’achat à « Reçu ».
- Une tâche qui attend l’accord d’une **aide ou d’une prime** (voir « Aides et primes ») y figure aussi.

![En attente](img/achats-prevoir.jpg)

::: {.phones}
![Ma semaine sur téléphone, dans le même ordre](img/tel-semaine.jpg)
:::

# Pièces

L’onglet Pièces montre où en est chaque pièce, puis, en en ouvrant une, ses tâches et ses achats ensemble, dans l’ordre où les faire.

## Vue d’ensemble

- Une **carte par pièce**, avec son icône : barre d’avancement, nombre de tâches à faire et heures restantes, « prête vers le … », achats à commander (en ambre).
- Cliquer sur une carte **ouvre la pièce**.
- La dernière carte, **« + Ajouter une pièce »**, ouvre la création de pièce.

![Vue d’ensemble des pièces](img/pieces.jpg)

## Créer une pièce : quelle pièce, puis quels travaux

La fenêtre « Nouvelle pièce » pose deux questions.

1. **Quelle pièce ?** Douze tuiles : Salle de bain, Salle d’eau, WC, Cuisine, Chambre, Salon, Bureau, Buanderie, Hall / entrée, Garage, Extérieur, Autre. Le nom se remplit tout seul (« Chambre 2 » s’il y en a déjà une) et la surface habituelle est proposée, avec la hauteur, les portes et les fenêtres ; tout reste modifiable.
2. **Qu’est-ce que tu veux y faire ?** Dix travaux à cocher, dont ceux qui vont d’habitude avec la pièce sont déjà cochés : Tout casser / vider, Plomberie, Électricité, Installer une cuisine, Installer les sanitaires, Carrelage, Changer le sol, Préparer les murs, Peindre, Changer les portes. Chaque case cochée propose « Moi / Un artisan » et seulement ses questions utiles (douche ou baignoire, où poser le carrelage, le plafond aussi, nombre de portes…).

HomeSoon montre en direct ce qu’il en déduit : les tâches et leurs durées, les fournitures avec leurs quantités et un prix indicatif, et un résumé « X tâches, Y h de travail pour toi (+ N chez un artisan) · budget indicatif ≈ Z € ». Un travail confié à un artisan ne prend pas vos heures et sa main-d’œuvre estimée s’ajoute au budget. Tout reste modifiable ensuite ; « Annuler » supprime ce qui vient d’être créé.

![Nouvelle pièce : salle de bain, avec ses mesures et ses travaux déjà cochés](img/nouvelle-piece.jpg){width=62%}

| Travaux | Questions | Ce que HomeSoon en déduit |
|---|---|---|
| Tout casser / vider | — | démolition, sacs à gravats (benne à partir de 8 m²) |
| Plomberie | — | arrivées et évacuations, plus longues s’il y a des sanitaires ou une cuisine |
| Électricité | — | prises et éclairage (étanche en pièce humide) |
| Installer une cuisine | longueur des meubles bas ; électroménager neuf | meubles, plan de travail, crédence, électroménager, montage |
| Installer les sanitaires | douche ou baignoire ; lavabo ; WC suspendu ou posé | équipements et leur pose, joints silicone |
| Carrelage | au sol, autour de la douche, sur tous les murs | quantité (+ 10 % de chute), ragréage, étanchéité en pièce humide, pose, joints |
| Changer le sol | — | sol (+ 10 %), sous-couche, plinthes |
| Préparer les murs | état des murs | rebouchage, ponçage, enduit si abîmé |
| Peindre | le plafond aussi | litres de peinture, plafond puis murs non carrelés |
| Changer les portes | nombre de portes | portes avec huisserie, pose |

Les durées sont comptées pour un débutant (par exemple environ 1 m² de carrelage par heure). Les prix sont des moyennes indicatives milieu de gamme, à corriger avec les vrais prix. Chaque tâche ainsi créée a son aide (« La méthode » et « Piège classique »).

## Une pièce ouverte

![Une pièce ouverte : tâches groupées par étape, et ce qu’il faut acheter avant](img/piece-ouverte.jpg)

- En tête : « ← Toutes les pièces », le nom de la pièce, le nombre de tâches à faire, les heures restantes et la date « prête vers le … ».
- Les tâches sont **groupées par étape**, numérotées, avec pour chaque étape le reste à faire et la date « finie vers le ». Les tâches faites sont cochées et barrées.
- **Case ronde** : marquer fait. **Poignée** : faire glisser pour changer l’ordre ; le planning suit cet ordre.
- **Titre** : ouvre la fiche. **Personne** : un clic ouvre un petit menu (un Homie, « Un artisan » ou « N’importe qui »). **Durée** : un clic la rend modifiable ; on tape « 3 » ou « 2-4 », puis Entrée. Tant qu’elles manquent, un bouton **« Qui ? »** ou **« Durée ? »** les demande.
- **Il te faut avant** : sous une tâche qui attend des fournitures, un encadré avec un cadenas, une jauge (« 0/1 reçu ») et une carte par achat, avec trois points : à commander, commandé, reçu. Un clic ouvre l’achat, **« Autre achat »** en ajoute un.
- Un achat relié à aucune tâche propose **« Pour quel travail ? »**, avec une proposition devinée d’après son nom.
- En bas, le champ **« Ajouter une tâche dans … »** : taper le titre puis Entrée ; l’étape est devinée d’après le titre.

## Le plan et les mesures d’une pièce

En haut de chaque pièce, **« Dessiner le plan »** ouvre le plan de la pièce. HomeSoon s’en sert pour calculer les durées et les quantités des nouvelles tâches.

- **La forme** : rectangle, en L, ou « Dessiner » pour poser les coins au doigt sur le quadrillage.
- **Les cotes** : on tape les longueurs en mètres, et le plan se dessine en même temps.
- **Portes et fenêtres** : on touche un mur, puis on ajoute. Leur place et leur taille se règlent.
- **Les calculs** arrivent tout de suite : surface du sol et du plafond, des murs (portes et fenêtres déduites), longueur de plinthes, litres de peinture.
- **« Noter juste ses mesures »** suffit si tu ne veux pas dessiner : surface, hauteur, portes et fenêtres.

Le plan apparaît aussi dans la pièce de Ma maison.

# Fiche d’une tâche ou d’un achat

Pour une nouvelle tâche, tu dis **quoi** et **où** ; HomeSoon prépare le reste, et tu changes seulement ce qui ne va pas. La fiche **ne montre que ce qui concerne ce qu’on remplit**.

![Fiche d’une tâche](img/fiche.jpg){width=55%}

- **Une tâche** : ce qu’il faut faire, dans quelle pièce (un menu, avec « + Nouvelle pièce… »), puis quatre lignes déjà remplies. Toucher une ligne, ou son bouton **« changer »**, l’ouvre :
  - **Durée** : estimée d’après le titre et les mesures de la pièce. Choix rapides (Je ne sais pas, 1 h, 2 h, une demi-journée, une journée, 2 jours) ou « au moins / au plus ».
  - **Qui** : N’importe qui, un Homie ou un artisan.
  - **Quand** : dès que possible, un jour précis, ou pas avant une date. L’étape est rappelée dessous, avec « autre étape ».
  - **À acheter** : les fournitures proposées, à décocher si tu les as déjà ; « ajouter » en note une autre.
- **Un achat** : Ce qu’il faut acheter ; Dans quelle pièce ? ; **Où en est-il ?** (à acheter, commandé, reçu) ; prix estimé ; délai habituel ou date de livraison ; montant payé ; magasin.
- **Un artisan** : si « Un artisan » est choisi, un bloc demande le prix du devis, ce qui est payé, et, si on veut, son **nom** et son **téléphone** (ils arrivent dans Ma maison).
- **Pour Ma maison** (facultatif) : la **référence** d’un achat (modèle, couleur, n° de lot) et **« Garanti jusqu’au »**, avec un raccourci « + 2 ans ».
- **Photos** : « Ajouter une photo » sur une tâche ou un achat (avant, pendant, après ; une facture, une étiquette). Elles sont réduites avant l’envoi et rangées dans un espace privé.
- **Plus d’options** : l’étape, le temps réellement passé, une note. Pour une tâche d’un modèle, « Comment s’y prendre ? » déplie les conseils pour débutant.
- Pour une tâche existante, un encadré en haut la situe : Chantier › Pièce, ce qu’elle attend, quand elle est prévue et par qui. Cliquer une pastille ouvre ce qu’elle désigne.
- Boutons : **Enregistrer**, **Annuler**, et **Supprimer** (avec « Annuler » dans le bandeau).

À l’écran, on ne parle que d’**étape** : pour une nouvelle tâche, l’étape se devine pendant qu’on tape le titre, et la ligne « Quand » la rappelle ; « autre étape » la change.

**Fournitures** : taper un nom puis Entrée ; si un achat de ce nom existe déjà dans le chantier, il est relié, sinon un nouvel achat est créé dans la même pièce. Une tâche peut avoir plusieurs fournitures : elle commence quand tout est livré. Règle simple : **les fournitures d’une tâche se notent dans la tâche**.

# Budget

L’onglet Budget répond à « combien ça coûte, et quand payer ».

![L’onglet Budget](img/budget.jpg){width=80%}

- **Chiffres en tête** : plafond (facultatif), **budget probable**, déjà payé, et reste à payer. Le budget probable = pour chaque pièce, le plus grand de son **enveloppe** et de ses achats et artisans chiffrés, plus une **marge pour les imprévus** (10 % par défaut).
- **Ces 30 prochains jours** : une phrase donne la somme à dépenser bientôt ; « Voir le détail » liste chaque achat, sa pièce, quand, et combien.
- **Mois par mois** : quand chaque achat sera payé, selon l’argent de côté et ce qu’on met de côté chaque mois. Si ces deux chiffres manquent, SoonAi les demande (« De côté aujourd’hui », « Mis de côté chaque mois », puis « Étaler mes achats ») au lieu de tout mettre à aujourd’hui.
- **Par pièce** : enveloppe, estimé, payé, reste à payer. Un clic sur une pièce ouvre la fenêtre des prix de ses achats ; **« Mettre les prix »** fait la même chose. « Ajouter des prix » et « N lignes sans prix » ouvrent seulement les achats qui n’ont pas de prix ; dans la liste, **« Mettre un prix »** le demande pour un seul achat. Un achat sans prix ne compte pas dans le calcul : HomeSoon le signale.
- **Liste d’achats**, par pièce ou par magasin, filtrable (à acheter / commandé, tout, reçu) : statut modifiable d’un clic, prix estimé ou payé, date de livraison.
- **À commander avant le …** : pour un achat pas encore commandé, le jour où la tâche qui en a besoin pourrait commencer, moins le délai de livraison. En rouge quand c’est urgent.
- **Payé en un geste** : quand un achat passe à « Reçu », ou qu’une tâche d’artisan est cochée, le bandeau propose « Payé 380 € ? ».

## Aides et primes

Quand une tâche peut donner droit à une aide (isolation, chauffage, électricité…), sa fiche le montre : le montant, les conditions, la page officielle, et si la demande se fait **avant** les travaux. HomeSoon les trouve d’après ta région en Belgique, sans intelligence artificielle ; « Mon profil » demande ton code postal et, si tu veux, ta situation.

- **« Je la demande »** suit l’aide : à demander, demandée, accordée, reçue. Les aides suivies apparaissent dans Budget.
- Une aide à demander avant les travaux garde la tâche hors du planning jusqu’à l’accord.
- **« Une aide pour ça ? »** pose la question à SoonAi. Les montants et conditions changent souvent : vérifie toujours sur la page officielle, et pense aux primes de ta commune.
- « À vérifier avant de commencer » rappelle les points sensibles (permis, mur porteur, amiante, gaz…). C’est un rappel, pas un avis juridique.

# Ma maison

**Ma maison** est le carnet de ta maison : tout ce que tes chantiers ont laissé, pièce par pièce. On l’ouvre depuis la carte « Ma maison » de Mes chantiers.

::: {.phones}
![Une pièce dans Ma maison](img/tel-maison.jpg)
:::

Il se remplit **tout seul** : chaque tâche cochée et chaque achat reçu y arrivent, de tous les chantiers, en cours ou terminés. Rien à saisir en plus.

- **Pièces** : une carte par pièce, avec l’année des travaux et leur nombre. Dans une pièce :
  - les **photos avant / après** ;
  - les **travaux faits**, avec le mois et qui s’en est chargé ;
  - les **matériaux** : magasin, prix, référence (fini de chercher la teinte exacte de la peinture) ;
  - les **artisans**, avec leur téléphone et leur devis, à un toucher ;
  - les **garanties** ;
  - une **note** libre pour la pièce.
- **Garanties** : toutes les garanties, rangées par date de fin. Une garantie qui se termine dans moins de 60 jours passe en ambre.
- **Entretiens** : ce qu’il faut entretenir régulièrement (chaudière, ventilation, détecteurs de fumée…), avec la prochaine date. HomeSoon propose les entretiens d’après ce que tu as installé, et « Ajouter un élément à entretenir » en crée un. **C’est fait** note la date, **Planifier** en fait une tâche du chantier.
- **Exporter en PDF** : un récapitulatif des équipements, garanties, prix et photos, par exemple pour l’assurance.

**C’est ma maison** : dans Réglages › Le chantier, cet interrupteur indique le chantier de ta maison. Toutes ses pièces sont alors dans le carnet, même celles où rien n’est encore fait, dans l’ordre du chantier.

![Ma maison sur ordinateur](img/maison-ordi.jpg)

# SoonAi sur les autres pages

Sur Ma semaine, Pièces, Budget et Réglages, la mascotte **SoonAi** en bas à droite ouvre une fenêtre de discussion ; la page reste utilisable derrière. C’est la même conversation que sur la page SoonAi. Ses propositions s’y présentent aussi en cartes à cocher, appliquées seulement avec « Appliquer » et annulables.

::: {.phones}
![SoonAi regarde une photo et propose une tâche](img/tel-soonai-photo.jpg)
:::

- **Photo** : l’appareil photo envoie une photo ; SoonAi dit ce qu’il voit, propose les tâches à ajouter et conseille un professionnel quand c’est sérieux. La photo sert seulement à répondre : elle n’est pas gardée.
- **Micro** : on peut aussi parler à SoonAi au lieu d’écrire ; la réponse est alors lue à voix haute (voir « Demander quelque chose à SoonAi »).
- **Le bilan de la semaine** : ce qui est fait, ce qui a glissé, et les trois priorités pour la suite.
- **Les ⓘ** : un petit ⓘ à côté d’un titre fait arriver SoonAi avec une bulle d’explication. « Compris » ou un clic ailleurs la renvoient ; « Une autre question ? » ouvre la discussion.
- **Notes de SoonAi** : les messages importants (la date a reculé, les heures à vérifier, les dépenses à venir) s’affichent en petites notes grises avec la mascotte, en une phrase, avec des boutons courts.
- **Ce que SoonAi peut te proposer** (Réglages) : cinq interrupteurs, pour ton compte seulement : Tâches, Fournitures, Achats, Heures des Homies, Argent. « Argent » est coupé au départ.

La mascotte est un petit robot blanc tout rond, coiffé d’un casque de chantier jaune ; son visage est un écran (yeux et bouche en vert). Il parle à la première personne, tutoie et encourage. Les animations se coupent si l’appareil demande moins de mouvement.

# Réglages

Réglages rassemble ce qu’on règle une fois et qu’on revient changer quand ça bouge. Chaque bloc a ses boutons « Enregistrer » et « Annuler mes changements » ; rien n’est enregistré avant le clic.

![Réglages › Tes Homies et leurs heures](img/reglages.jpg){width=60%}

## 1. Tes Homies et leurs heures

Les Homies sont communs à tous les chantiers : Réglages en montre un résumé, avec « Une absence ? » et « Régler tes Homies ».

- **Semaine type** : pour chaque personne, un nombre d’heures possibles par jour, du lundi au dimanche. « + Un Homie » ajoute quelqu’un. L’ordre des personnes fixe leur couleur.
- **Absences et exceptions** : une période (du… au…), pour tout le monde ou une personne, avec un nombre d’heures par jour qui remplace la semaine type : congés, week-end sans chantier, journée de rattrapage.
- **Renommer un Homie** met aussi à jour ses tâches dans tous les chantiers, après confirmation.
- Ce sont les heures qu’on compte **vraiment** passer sur le chantier, pas tout son temps libre. HomeSoon les partage entre les chantiers en cours, sans jamais compter deux fois la même heure.

## 2. Le chantier

- Nom du chantier.
- **L’argent** : plafond à ne pas dépasser, marge pour les imprévus, **argent disponible maintenant** et **rentrées par mois** (facultatifs) : si l’un des deux est rempli, HomeSoon ne fait commander les fournitures et venir les artisans que quand l’argent est là.
- **C’est ma maison** (interrupteur) : toutes les pièces de ce chantier forment le carnet « Ma maison ».
- **Chantier terminé** (interrupteur) : le ranger dans les archives.
- « Supprimer le chantier » n’est possible que si le chantier ne contient plus aucune tâche ; sinon, on l’archive.

## 3. Ton programme chaque matin

Une notification avec les travaux prévus ce jour-là, les achats à commander et les livraisons attendues. Le lundi, SoonAi te félicite aussi pour tout ce qui a été fait la semaine passée ; « Voir le bilan de la semaine passée » le rouvre quand tu veux.

- Réglage pour **cet appareil** : chacun active le sien (« Activer les notifications »).
- **Pour qui ?** : un Homie, ou tout le monde.
- **À quelle heure ?** : de 6 h à 9 h 30, 7 h 30 au départ.
- « M’envoyer un essai » pour vérifier, « Désactiver » pour arrêter.
- Sur iPhone, il faut d’abord ajouter HomeSoon à l’écran d’accueil : « Comment faire ? » l’explique.

## 4. Corbeille

Ce qui a été supprimé ces 30 derniers jours, par toi ou un Homie : tu peux le remettre d’un clic.

## 5. Ce que SoonAi peut te proposer

Les cinq interrupteurs décrits plus haut (Tâches, Fournitures, Achats, Heures des Homies, Argent). Réglage personnel : il vaut pour ton compte, sur tous tes chantiers.

## 6. Réglages avancés

Fermé par défaut, car les valeurs proposées conviennent dans la plupart des cas.

- **Les pièces** : renommer une pièce, changer l’ordre avec ↑ ↓ (le planning suit cet ordre). Donner à une pièce le nom d’une autre **fusionne** les deux, après confirmation.
- **Les étapes du chantier** : la liste des étapes, dans l’ordre où elles s’enchaînent dans chaque pièce, avec les types de travaux rangés dans chacune. On peut renommer une étape, la monter ou la descendre, la supprimer, en ajouter une. « Revenir aux étapes proposées » remet les 8 étapes de départ. Les étapes sont propres à chaque chantier.

# Comment le planning est calculé

Le planning est recalculé à chaque changement et à chaque ouverture : une tâche non faite glisse d’elle-même aux jours suivants, et la date de fin suit le rythme réel.

1. **Heures disponibles par jour** : pour chaque Homie, la semaine type, remplacée par les exceptions qui couvrent ce jour.
2. **Cette semaine, les heures déclarées, entières** : les 7 prochains jours sont planifiés avec ces heures, sans réduction. Le planning de la semaine est un vrai programme.
3. **Au-delà, le rythme réel de chacun** : pour chaque personne, travail coché ÷ heures déclarées, sur 14 et sur 28 jours, tiré vers 100 % tant qu’il y a peu de recul, borné entre 40 % et 130 %. Il suffit de cocher les tâches, au moins une fois par semaine.
4. **Durée de chaque tâche** : le milieu entre « au moins » et « au plus », corrigé d’après le temps réellement passé sur les tâches déjà faites. Sans durée : 2 h « à estimer ».
5. **Ce qui est déjà fait aujourd’hui** est retiré des heures du jour.
6. **Achats pas encore reçus** : une tâche qui attend un achat pas encore commandé n’est pas planifiée, et ce qui vient après elle dans la pièce attend aussi ; elle est montrée dans « En attente ». Dès que l’achat est commandé, elle entre dans le planning, après la livraison. Sans date de livraison, HomeSoon suppose une livraison après le délai de l’achat (7 jours par défaut). Les tâches **confiées à un artisan** sont placées sur une ligne « Artisan » et ne prennent pas vos heures.
7. **Argent disponible** (si réglé) : ce qui est déjà commandé, reçu ou fait et pas encore payé passe en premier ; ensuite les fournitures et les artisans chiffrés sont financés dans l’ordre où le planning en a besoin. Ce qui dépasse l’argent du moment attend le mois où les rentrées le couvrent : la commande, la livraison, les tâches qui en dépendent et la date de fin reculent d’autant.
8. **Ordre de placement** : les tâches à **jour fixé** sur leur jour, puis les tâches en retard, les tâches « pas avant le », et toutes les autres dans l’**ordre des pièces** puis des tâches, en respectant les **étapes**.
9. **Répartition** : une tâche avec une personne n’utilise que ses heures. Sans personne, chaque jour une seule personne y travaille, celle qui a le plus de temps libre. Jamais de morceau de moins d’une heure, sauf s’il ne reste que ça.
10. **Date de fin** : le dernier jour où une tâche est placée (au-delà de deux ans : « dans plus de 2 ans »).

## Les étapes du chantier

Dans chaque pièce, les étapes s’enchaînent toujours dans cet ordre :

1. Démolition
2. Plomberie et électricité
3. Murs, isolation, plâtre
4. Sols
5. Carrelage
6. Menuiserie et équipements (meubles, portes, plinthes, sanitaires, électroménager, crédence)
7. Peinture
8. Finitions et nettoyage

- Une tâche d’une étape ne commence pas avant le **lendemain** de la fin prévue des étapes précédentes **de la même pièce**. Les tâches d’une même étape peuvent se faire en parallèle, et deux pièces avancent indépendamment.
- L’étape se devine d’après le titre de la tâche (« Poser le parquet » → Sols) ; on peut la changer.
- Quand une étape retarde une tâche, la fiche le dit : « Commence le …, après l’étape … de la pièce ».

**Plusieurs chantiers** : tous les chantiers en cours sont planifiés ensemble, sur les mêmes heures. La priorité est l’ordre dans « Mes chantiers » : le chantier de priorité 1 se sert d’abord, le suivant prend le temps qui reste.

# Partage, compte et données

Tout est enregistré en ligne et partagé avec les membres de ton foyer ; rien ne s’écrit tout seul, seulement quand quelqu’un agit.

- **Créer un compte** : adresse e-mail et mot de passe (8 caractères au moins). Pense à regarder dans tes spams pour le message de confirmation.
- **Ton foyer** : « Mon compte › Mon foyer », ou « Inviter » à côté de Tes Homies. La personne ouvre HomeSoon avec l’adresse indiquée et choisit « Rejoindre », « Plus tard » ou « Non merci » ; l’invitation reste valable 14 jours. Si elle accepte, elle verra et modifiera tous tes chantiers, comme toi.
- **En direct** : une modification faite par l’un apparaît chez l’autre sans recharger.
- **Annuler** : après chaque action qui modifie des données (cocher, repousser, déplacer, supprimer, garder les propositions de SoonAi…), un bandeau propose « Annuler » pendant quelques secondes.
- **Confirmations** : les actions qui touchent plusieurs tâches d’un coup (renommer une pièce ou un Homie, fusionner, supprimer un chantier) passent par une fenêtre qui dit combien de tâches changent.
- **Gardé sur l’appareil seulement** : la personne choisie dans « Ta prochaine étape », la durée affichée du planning, les messages déjà vus.
- **Export** : « Mon compte › Exporter (CSV) » télécharge toutes les tâches, lisibles dans un tableur.
- **Supprimer mon compte** : dans Mon compte ; écrire SUPPRIMER pour confirmer. Si tu es seul dans ton foyer, tous tes chantiers, photos et ton carnet Ma maison sont effacés ; sinon, les autres gardent les chantiers partagés. Pense à exporter avant.
- **Erreurs** : si un enregistrement échoue, un message le dit en clair (« Vérifie ta connexion ») avec un bouton pour réessayer.

Infos légales et confidentialité : evripro.github.io/homesoon/legal.html
