class Item:
    """
    Représente un item dans le jeu.

    Attributs :
        name (str): Le nom de l'objet.
        image_name (str): Le nom du fichier image de l'objet.
        tk_image (PhotoImage): L'objet image Tkinter.
        merge_dict (dict): Dictionnaire des combinaisons possibles avec d'autres objets.
    """

    def __init__(self, name):
        """
        Initialise un nouvel item.

        Args:
            name (str): Le nom de l'item.
        """
        self.name = name
        self.image_name = name + ".jpg"
        self.tk_image = None
        self.merge_dict = {}

    def add_merge(self, item2, result):
        """
        Ajoute une combinaison possible avec un autre item.

        Args:
            item2 (Item): L'item avec lequel cet objet peut être combiné.
            result (Item): L'item résultant de la combinaison.
        """
        self.merge_dict[item2] = result

    def __str__(self):
        """Retourne une représentation textuelle de l'item."""
        return f"Item(name={self.name})"