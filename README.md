
# Notre infinite-crafter revisité

Étudiants : Mégane DEBUREAUX, Hélène GARDETTE, Gabin OLLIER, Chloé POYET

## Rappel du principe du jeu

Notre projet est un crafteur infini. Il s'agit d'un jeu dans lequel le joueur dispose des quatre éléments de base (_Eau_, _Terre_, _Feu_, _Air_) qu'il peut fusionner pour en créer des nouveaux.

Par exemple, s'il fusionne _Eau_ et _Terre_, il obtient _Plante_.

Une fois qu'un objet a été créé, il peut être réutilisé à l'infini, jusqu'à ce que toutes les combinaisons aient été découvertes. Dans le cadre de notre projet, nous avons défini deux modes de jeu :

- Un mode de jeu _Classique_ comportant une centaine de combinaisons, correspondant à la définition donnée ci-dessus.
- Un mode de jeu _INSA_, qui est une version revisitée, basée sur les quatre éléments suivants : _Étudiant_, _Bâtiment_, _Turne_ et _Boulgour_.

## Instructions d'utilisation

Pour lancer le jeu, il faut exécuter le fichier `main.py` depuis la racine du projet. Si le programme est exécuté depuis un autre répertoire, un message d'erreur s'affichera pour le signaler.
Si le répertoire est le bon, une fenêtre "Menu Principal" s'ouvre, et le joueur peut entrer son pseudo. C'est sous ce pseudo que seront enregistrées ses parties. Il doit donc le conserver.

Dans la fenêtre suivante, le joueur peut soit commencer une nouvelle partie, soit reprendre une de ses parties précédentes.

### Commencer une nouvelle partie

Le joueur choisit à gauche de la fenêtre son mode de jeu :

- _Classique_ : les éléments proposés sont les éléments ordinaires pour ce type de jeu (eau, terre, air, feu et leurs dérivés)

- _INSA_ : les éléments proposés sont inspirés de la vie étudiante à l'INSA

Une fois le mode de jeu choisi, le joueur clique sur le bouton _Nouvelle partie_. Il peut alors choisir le nom sous lequel la partie sera sauvegardée. Ce nom ne peut pas être vide (un message d'erreur s'affiche si c'est le cas). En cliquant sur _Valider_, il lance la partie.

### Reprendre une partie

Les parties sauvegardées apparaissent dans la liste déroulante à droite de la fenêtre. Le joueur clique sur la partie qu'il souhaite reprendre, puis sur _Charger_ pour lancer la partie.

### Supprimer une partie

Les parties sauvegardées apparaissent dans la liste déroulante à droite de la fenêtre. Le joueur clique sur la partie qu'il souhaite supprimer, puis sur _Supprimer_. La liste des parties sauvegardées est mise à jour automatiquement.

Si le joueur change d'avis, il peut cliquer sur le bouton _Annuler_.

### Quitter

Le bouton _Quitter_ en rouge en haut de la fenêtre permet de fermer la fenêtre.

### Sécurités

Pour limiter les erreurs dans le menu, plusieurs sécurités ont été mises en place :

- Limites de caractères : chacune des zones de saisie possède une limite de 20 caractères. En effet, leur contenu sert à créer des fichiers / dossiers, il ne faut donc pas laisser la possibilité d'entrer trop de caractères.
- Gestion des caractères interdits : dans la plupart des systèmes d'exploitation, les caractères spéciaux (<, >, :, ", /, \\, |, ?, et *) sont interdits dans les noms de fichiers et de dossiers. Il est donc impossible de les entrer dans les zones de saisie (fonction de vérification).
- Gestion des zones de saisies vides : si l'utilisateur valide une zone de saisie vide, un message d'erreur lui est envoyé et la validation est annulée pour lui permettre de modifier sa saisie.

### Jeu

Lorsqu'une partie est créée ou chargée, la fenêtre de jeu s'ouvre. À droite de la fenêtre apparaissent les éléments à fusionner, avec leurs noms et illustrations correspondants. Lorsqu'un élément ne peut plus être fusionné (il n'appartient à aucun combinaison non découverte), il apparaît grisé. On ne peut plus accéder à cet élément. La recherche des éléments inutiles est notre premier "algorithme non trivial".

Pour fusionner deux éléments, le joueur peut récupérer les éléments qu'il souhaite fusionner dans la liste déroulante à droite de la fenêtre en cliquant sur l'élément voulu. Une image apparaît, qu'il peut déplacer à sa guise avec la souris.

Lorsque deux éléments sont superposés et qu'une combinaison entre eux existe, ils fusionnent et le l'élément résultant apparaît à leur place. Il est alors débloqué dans la liste à droite de la fenêtre et peut être utilisé à l'infini pour créer d'autres combinaisons.

Le score s'affiche en haut de la fenêtre de jeu. Chaque combinaison permet d'ajouter 1 au score. Il y a 90 éléments à trouver pour le mode Classique, et 64 éléments pour le mode INSA.

Un système d'indices est mis en place pour guider le joueur : en cliquant sur le bouton "Indice", il lui est indiqué un élément qu'il peut obtenir avec ceux dont il dispose déjà. La recherche de cet élément se fait en parcourant les combinaisons possibles, ce qui constitue notre second "algorithme non trivial".

Enfin, une icône de poubelle est visible en bas à gauche de l'écran. En glissant un élément dessus, il est supprimé, et si le joueur clique sur la poubelle, cela supprime tous les éléments dans la zone de jeu.

## Difficulté du projet

L'algorithme complexe de notre projet réside dans la recherche des éléments devenus inutiles. En effet, les données des combinaisons sont stockées dans le CSV, dans une structure qui s'apparente à celle d'un graphe.
Pour explorer les combinaisons et déterminer les éléments devenus inutiles, nous devons donc effectuer un parcours de graphe.

Nous avons aussi un algorithme de recherche d'indices, permettant d'indiquer à l'utilisateur un élément accessible "en un coup". Il fonctionne donc lui aussi grâce à un parcours de graphe.

## Implication des membres du groupe

- DEBUREAUX Mégane : 25%
- GARDETTE Hélène : 25%
- OLLIER Gabin : 25%
- POYET Chloé : 25%