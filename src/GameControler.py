from GameModel import GameModel
from GameView import GameView
from Item import Item
from MenuControler import MenuControler

class GameControler:
    
    def __init__(self, global_controler, pseudo, save_path):
        
        self.game_model = GameModel(save_path)
        self.game_view = GameView(self)
        self.score = len(self.game_model.discovered_items)
        self.pseudo = pseudo
        self.global_controler = global_controler

    
    def change_score(self, gamemodel):
        """
<<<<<<< HEAD
        initialise et change le score au fur et à mesure

        Parameters
        ----------
        gamemodel : classe
=======
            Parameters
            ----------
            gamemodel : classe
>>>>>>> main

            Returns
            -------
            score : indique le nombre d'items découverts 
            nb_all_items :indique le nombre d'items en tout
        """
        
        score = self.score
        list_items = []
        nb_all_items = 0
        for item in gamemodel.items_dict.keys:
            list_items.append(item)
        
        nb_all_items = len(list_items)
        
        return score, nb_all_items
        
        
        
        
    def get_merged_item(self, item_1, item_2):
        """
        Permet de retourner le résultat de la fusion de deux items, ou renvoie qu'il n'y en a pas
        
        Parameters
        ----------
        item_1 : premier item selectionné par le joueur
        item_2 : deuxième item selectionné par le joueur
        
        Returns
        -------
        item qui est le resultat de la fusion des deux autres
            

        """
        
        return item_1.merge_dict.get(item_2, None)  
        
        
    def update_items_list(self, item_1, item_2):
        """
        permet de mettre à jour la liste des éléments découverts dans le modèle, ainsi que l'interface correspondante dans la vue

        Parameters
        ----------
        item_1 : premier item selectionné par le joueur
            
        item_2 : deuxième item selectionné par le joueur

        Returns
        -------
        None.

        """
        
        result = self.get_merged_items(item_1, item_2)
        
        if  result != None:
            self.game_model.unlock_item(result)
            
            self.game_view.add_item_to_items_list(result)
                
                       
    def find_useless_items(self):
        """
        Permet de trouver les items pour lesquels il n'y a plus de d'action à réaliser. Tous les items possible ont été débloqué avec lui.

        Returns : 
        -------
        None.

        """
        discovered_items = self.game_model.discovered_items
        
        useless_items = set()

        for item_i in discovered_items :
            results_with_item_i = []
            for result in item_i.merge_dict.values():
                results_with_item_i.append(result)
                
            results_in_discovered_items = True
            i = 0
            while results_in_discovered_items  == True and  i <= len(discovered_items):
                for result in results_with_item_i:
                    if result not in discovered_items:
                        results_in_discovered_items = False
                i += 1
                        
            if results_in_discovered_items == True :
                useless_items.add(item_i)

        return list(useless_items)
        
    def get_hint():
        """
        parcourt le dictionnaire et trouve le/les élément(s) que l’on peut créer en deux coups à partir de ceux déjà découverts, 
        pour aider le joueur

        Returns
        -------
        None.
        """
        
    def return_to_menu(self, event=None):
        """
        permet de retourner au menu (sauvegarde automatiquement la partie)
        """
        self.game_model.write_save()
        self.global_controler.switch_to_menu(self.pseudo)
        
    def quit(self, event=None):
        """
        permet de quitter le jeu (sauvegarde automatiquement la partie)
        """
        self.game_model.write_save()
        self.game_view.quit()
        
if __name__ == "__main__":
    
    GameControler("..\\saves\\ln test\\test.csv")
    