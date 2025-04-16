

class Item:
    """
    Représente un item dans le jeu.

    Attributs :
    ----------
    name : str
        Le nom de l'objet.
    image : str
        Le chemin vers l'image associée à l'objet.
    merge_dict : dict
        Un dictionnaire contenant les combinaisons possibles avec d'autres objets.

    Méthodes :
    ---------
    is_unlocked():
        Vérifie si l'objet est débloqué.
    add_merge(item2, result):
        Ajoute une combinaison possible avec un autre objet dans le dictionnaire des comnbinaisons.
    """

    def __init__(self, name):
        """
        Initialise un nouvel objet avec un nom.

        Paramètres :
        -----------
        name : str
            Le nom de l'objet.
        """
        self.name = name
        self.image = "assets/" + name + ".png"
        self.merge_dict = {}

    def is_unlocked(self):
        """
        Vérifie si l'objet est débloqué.

        Retourne :
        ---------
        bool
            True si l'objet est débloqué, False sinon.
        """
        pass

    def add_merge(self, item2, result):
        """
        Ajoute une combinaison possible avec un autre objet.

        Paramètres :
        -----------
        item2 : str
            Le nom de l'autre objet avec lequel cet objet peut être combiné.
        result : str
            Le résultat de la combinaison.
        """
        self.merge_dict[item2] = result