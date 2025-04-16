class Item:
    """
    Represente un item dans le jeu.

    Attributs :
    ----------
    name : str
        Le nom de l'objet.
    image : str
        Le chemin vers l'image associee a l'objet.
    merge_dict : dict
        Un dictionnaire contenant les combinaisons possibles avec d'autres objets.

    Methodes :
    ---------
    is_unlocked():
        Permet de savoir si l'item a été découvert ou non par l'utilisateur
    add_merge(item2, result):
        Ajoute une combinaison possible avec un autre objet dans le dictionnaire des combinaisons.
    """

    def __init__(self, name):
        """
        Initialise un nouvel objet avec un nom.

        Parametres :
        -----------
        name : str
            Le nom de l'objet.
        """
        self.name = name
        self.image = "assets/" + name + ".png"
        self.merge_dict = {}

    def is_unlocked(self):
        """
        Verifie si l'objet est debloque.

        Retourne :
        ---------
        bool
            True si l'objet est debloque, False sinon.
        """
        pass

    def add_merge(self, item2, result):
        """
        Ajoute une combinaison possible avec un autre objet.

        Parametres :
        -----------
        item2 : str
            Le nom de l'autre objet avec lequel cet objet peut etre combine.
        result : str
            Le resultat de la combinaison.
        """
        self.merge_dict[item2] = result