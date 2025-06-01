from GameModel import GameModel
from GameView import GameView
import random

class GameControler:
    
    def __init__(self, global_controler, pseudo, save_path):
        
        self.game_model = GameModel(save_path)
        self.game_view = GameView(self)
        self.score = len(self.game_model.discovered_items)
        self.pseudo = pseudo
        self.global_controler = global_controler

    
    def change_score(self, gamemodel):
        """
            Parameters
            ----------
            gamemodel : classe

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
        
        
    def merge_items(self, item_1, item_2, event):
        """
        Permet de mettre à jour la liste des éléments découverts dans le modèle, ainsi que l'interface correspondante dans la vue
        C'est un callback appelé par les DragManager lorsqu'un item est déposé sur un autre.
        
        Parameters
        ----------
        item_1 : premier item selectionné par le joueur
            
        item_2 : deuxième item selectionné par le joueur

        Returns
        -------
        None.

        """
        new_item = item_1.merge_dict.get(item_2, None)
        if new_item is None:
            return
        self.game_model.unlock_item(new_item)
        self.game_view.refresh_ui()
        self.game_view.create_draggable_widget(new_item, event)
        
                       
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
        
    def get_hint(self):
        """
        parcourt le dictionnaire et trouve le/les élément(s) que l’on peut créer en un coups à partir de ceux déjà découverts, 
        pour aider le joueur

        Returns
        -------
        Item or None.
        """
        discovered_items = self.game_model.discovered_items
        if not discovered_items:
            return None

        results = []

        for item_1 in discovered_items:
            can_merge_with_item_1 = item_1.merge_dict.keys()

            for item_2 in can_merge_with_item_1: 
                if item_2 in discovered_items: 
                    result = item_1.merge_dict[item_2]
                    if (result not in discovered_items) and (result not in results):
                        results.append(result) 
        
        if not results:
            return None
                    
        return random.choice(results)

    
    def display_hint(self):
        hint_item = self.get_hint()
        if hint_item:
            self.game_view.display_hint_popup(f"Essayez de faire ceci : '{hint_item.name}'.")
        else:
            self.game_view.display_hint_popup("Pas d'indice pour le moment...") # Note : ça ne devrait jamais arriver sauf si le joueur a tout débloqué


    def clear_all_draggable_items(self, event=None):
        """Clear all draggable items from the canvas"""
        for widget in self.game_view.winfo_children():
            if hasattr(widget, 'is_draggable') and widget.is_draggable:
                widget.destroy()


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
