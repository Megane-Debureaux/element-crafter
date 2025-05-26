## Notre infinite-crafter revisité

Etudiants : Mégane DEBUREAUX, Hélène GARDETTE, Gabin OLLIER, Chloé POYET

#Rappel du principe du jeu

Notre projet consiste en un crafteur infini. Il s'agit d'un jeu dans lequel le joueur dispose des quatres éléments de base (eau, terre, feu, air) qu'il peut fusionner pour en créer des nouveaux.
Par exemple, s'il fusionne "eau" et "terre", il obtient "plante".
Une fois qu'un objet a été créé, il peut être réutilisé à l'infini. Nous avons créé une centaine de combinaisons possibles. L'objectif du jeu est de toutes les découvrir.

#Instructions d'utilisation

Pour lancer le jeu, il faut exécuter le fichier main.py dans un environnement python. Une fenêtre "Menu Principal" s'ouvre. Le joueur entre alors son pseudo. C'est sous ce pseudo que seront enregistrées ses parties. Il doit donc le conserver. 
Dans la fenêtre suivante, le joueur peut soit commencer une nouvelle partie, soit reprendre une de ses parties précédentes.

Pour commencer une nouvelle partie, le joueur choisit à gauche de la fenêtre son mode de jeu : 
- classique : les éléments proposés sont les éléments ordinaires pour ce type de jeu (eau, terre, air, feu, mer, plante, ect...)
- INSA : les éléments proposés sont inspirés de la vie étudiante à l'INSA 
Une fois le mode de jeu choisi, le joueur clique sur le bouton "Nouvelle partie". Il peut alors choisir le nom sous lequel la partie sera sauvegardée. Ce nom ne peut pas être vide. En cliquant sur "Valider", il lance la partie.

Pour charger une partie précédentes : 
Les parties sauvegardées apparaissent dans la liste déroulante à droite de la fenêtre. Le joueur clique sur la partie qu'il souhaite reprendre, puis sur "Charger" pour lancer la partie.

Pour supprimer une partie sauvegardée :
Les parties sauvegardées apparaissent dans la liste déroulante à droite de la fenêtre. Le joueur clique sur la partie qu'il souhaite supprimer, puis sur "Supprimer". La liste des parties sauvegarées est mise à jour automatiquement.

Si le jouant change d'avis, il peut cliquer sur le bouton "Annuler".
Le bouton "Quitter" en rouge en haut de la fenêtre permet de femer la fenêtre.

Lorsqu'une partie est créée ou chargée, la fenêtre de jeu s'ouvre. A droite de la fenêtre apparaissent les éléments à fusionner, avec leurs noms et illustrations correspondants. Lorsqu'un élément ne peut plus être fusionné (il n'appartient à aucun combinaison non découverte), il apparaît grisé.
Pour fusionner deux éléments, le joueur clique ssur le premier élément qu'il souhaite fusionner, puis sur le second. Ils apparaissent côte à côte au milieu de la fenêtre. Lorsque le joueur clique sur le bouton "Fusionner", l'élément résultant apparaît en dessous. Il est également disposible dans la liste des éléments à gauche de la fenêtre.
Le score s'affiche en bas de la fenêtre de jeu. Chaque combinaison permet d'ajouter 1 au score. Il y a 96 combinaisons à trouver pour le mode Classique, et ..... combinaisons pour le mode INSA.

#Difficulé du projet
