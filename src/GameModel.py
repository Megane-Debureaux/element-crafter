import csv
from Item import Item
from pprint import pprint

class GameModel:
    """
        Le modèle du jeu.

        Propriétés:
            items_dict (dict): Un dictionnaire contenant tous les items du jeu, indexés par leur nom.
            discovered_items (set): Un ensemble contenant les items découverts par le joueur.
            save_path (str): Le chemin vers le fichier de sauvegarde.
        """
    def __init__(self, save_path):
        
        self.path_to_csv_insa = "assets/donnees_version_insa.csv"
        self.path_to_csv_classic = "assets/donnees_version_classique.csv"
        
        self.items_dict = dict()
        self.discovered_items =  set()

        self.save_path = save_path

        self.read_save()

    def read_save(self):
        """
        Lit les données de sauvegarde du joueur à partir du fichier spécifié par `save_path`.
        Cette méthode charge le mode de jeu et la liste des items précédemment découverts par le joueur.
        Elle appelle ensuite `load_gamemode_items` pour initialiser les items spécifiques au mode de jeu.
        """
        with open(self.save_path, 'r', encoding='utf-8', newline='') as file:
            reader = csv.reader(file)
            first_row = next(reader)
            if (len(first_row) == 0):
                raise ValueError("Gamemode line is empty.")
            self.gamemode = first_row[0]

            self.load_gamemode_items()

            for row in reader:
                if row and len(row) > 0 and row[0] in self.items_dict.keys():
                    item_name = row[0]
                    item = self.get_or_create_item(item_name)
                    self.unlock_item(item)
                else:
                    print(f"/!\\ Skipping malformed row in {self.save_path}: {row}")


    def load_gamemode_items(self):
        """
        Charge la configuration des items et de leurs combinaisons possibles en fonction du mode de jeu (`self.gamemode`).
        Les données sont lues à partir d'un fichier CSV (soit `self.path_to_csv_insa` ou `self.path_to_csv_classic`).
        Les items de base (débloqués par défaut) sont identifiés et ajoutés aux `discovered_items`.
        Les recettes de combinaison sont stockées dans le `merge_dict` de chaque item.
        """
        if self.gamemode == "INSA":
            path = self.path_to_csv_insa
        else:
            path = self.path_to_csv_classic

        with open(path, 'r', encoding='utf-8') as file: 
            reader = csv.reader(file, delimiter=';')
            header = next(reader) 
            for row in reader:
                if len(row) >= 3:
                    item_1_name, item_2_name, result_name = row[0], row[1], row[2]

                    result = self.get_or_create_item(result_name)

                    if item_1_name == "" and item_2_name == "": # the item is unlocked by default
                        self.unlock_item(result)
                        continue

                    item_1 = self.get_or_create_item(item_1_name)
                    item_2 = self.get_or_create_item(item_2_name)

                    if (item_2 in item_1.merge_dict) or (item_1 in item_2.merge_dict):
                        print(f"/!\\ Duplicate merge found in {path}: {item_1_name} + {item_2_name}")
                        continue

                    item_1.add_merge(item_2, result)
                    item_2.add_merge(item_1, result)
                    
                else:
                    print(f"/!\\ Skipping malformed row in {path}: {row}") 
        
    def write_save(self):
        """Écrit l'état actuel du jeu (mode de jeu et items découverts) dans le fichier de sauvegarde."""
        with open(self.save_path, 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)

            writer.writerow([self.gamemode])

            for discovered_item in self.discovered_items:
                writer.writerow([discovered_item.name])


    def get_or_create_item(self, item_name):
        """
        Récupère un item existant par son nom ou le crée s'il n'existe pas.

        Args:
            item_name (str): Le nom de l'item.

        Returns:
            Item: L'objet Item correspondant.
        """
        item = self.items_dict.get(item_name, None)
        if item is None:
            item = Item(item_name)
            self.items_dict[item_name] = item
        return item


    def unlock_item(self, item):
        """
        Débloque un item et l'ajoute à la liste des items découverts.

        Args:
            item (Item): L'item à débloquer.
        """
        self.discovered_items.add(item)
        self.write_save()

# Tests :
if __name__ == "__main__":
    game_model = GameModel("saves/test_save.csv")
    
    print("Game-mode:", game_model.gamemode)

    print("\nDiscovered items:")
    for item in game_model.discovered_items:
        print(item)
    print("\nItems dictionary:")
    for item_name, item in game_model.items_dict.items():
        print(item.name)
        for key, value in item.merge_dict.items():
            print(f"        + {key} = {value}")