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
        self.image_name = name + ".jpg"
        self.tk_image = None
        self.merge_dict = {}

    def add_merge(self, item2, result):
        """
        Ajoute une combinaison possible avec un autre objet.

        Parametres :
        -----------
        item2 : str
            L'item avec lequel cet objet peut etre combine.
        result : str
            L'item qui est le resultat de la combinaison.
        """
        self.merge_dict[item2] = result

    def __str__(self):
        return f"Item(name={self.name})"