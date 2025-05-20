from GameModel import GameModel
from GameView import GameView
from Item import Item
from MenuControler import MenuControler

class GameControler:
    
    def __init__(self, global_controler, pseudo, save_path):
        
        self.pseudo = pseudo
        self.game_model = GameModel(save_path)
        self.game_view = GameView()
        self.item = Item()
        self.menu_controler = MenuControler()
        self.score = len(self.game_model.discovered_items)
        self.useless_items = set()
    
    def change_score(self, gamemodel):
        """
        Parameters
        ----------
        self.score : TYPE
            DESCRIPTION.
        GameModel : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        
        score = self.score
        #while score != len(self.game_model)
        
        
        
        
    def get_merged_items(self, item_1, item_2):
        
        return item_1.merge_dict.get(item_2, None)  
        
        
    def update_items_list(self, item_1, item_2):
        
        result = self.get_merged_items(item_1, item_2)
        
        if  result != None:
            self.game_model.unlock_item(result)
            
            self.game_view.add_item_to_items_list(result)
                
                       
    def find_useless_items(self):
        """
        Permet de trouver les items pour lesquels il n'y a plus de d'action à réaliser. Tous les items possible ont été débloqué avec lui.

        Returns : une liste des items inutiles 
        -------
        None.

        """
        all_items = self.game_model.items_dict
        discovered_items = self.game_model.discovered_items
        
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
                self.useless_items.append(item_i)
        
    def get_hint():
        """
        parcourt le dictionnaire et trouve le/les élément(s) que l’on peut créer en deux coups à partir de ceux déjà découverts, 
        pour aider le joueur

        Returns
        -------
        None.
        """
        
    def return_to_menu(self):
        """
        permet de retourner au menu (sauvegarde automatiquement la partie)
        """
        self.game_model.write_save()
        self.menu_controler.menu_view.mainloop
        
    def quit(self):
        self.game_view.quit()

if __name__ == "__main__":
    
    GameControler("..\\saves\\ln test\\test.csv")
    