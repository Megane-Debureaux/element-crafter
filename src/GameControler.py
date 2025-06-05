from GameModel import GameModel
from GameView import GameView
import random

class GameControler:
    """
        Le contrôleur du jeu.

        Propriétés:
            global_controler (GlobalController): Le contrôleur global de l'application.
            game_view (GameView): La vue du jeu.
            game_model (GameModel): le modèle du jeu.
            pseudo (str): Le pseudo du joueur.
            save_path (str): Le chemin vers le fichier de sauvegarde.
    """
    def __init__(self, global_controler, pseudo, save_path):
        
        
        self.global_controler = global_controler
        self.game_model = GameModel(save_path)
        self.game_view = GameView(self)
        self.pseudo = pseudo

    
    def get_score(self):
        """
        Récupère le score actuel du joueur.

        Returns:
            tuple[int, int]: Le nombre d'items découverts et le nombre total d'items.
        """
        
        score = len(self.game_model.discovered_items)
        total = len(list(self.game_model.items_dict.keys()))
        
        return score, total
        
        
    def merge_items(self, item_1, item_2, event):
        """
        Fusionne deux items et met à jour le modèle et la vue.

        Args:
            item_1 (Item): Le premier item.
            item_2 (Item): Le deuxième item.
            event (Event): L'événement de dépôt (drag and drop).
        """
        new_item = item_1.merge_dict.get(item_2, None)
        if new_item is None:
            return
        self.game_model.unlock_item(new_item)
        self.game_view.refresh_ui()
        
        self.game_view.create_draggable_widget(new_item, event)

        self.game_view.after(50, self.end_game)
        
                       
    def find_useless_items(self):
        """
        Identifie les items avec lesquels aucune nouvelle combinaison ne peut être faite.

        Returns:
            list[Item]: La liste des items devenus inutiles.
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
        Trouve un item qui peut être créé à partir des items découverts.

        Returns:
            Item | None: Un item pouvant être créé, ou None si aucun indice n'est disponible.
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
        """Affiche une fenêtre popup avec un indice pour le joueur."""
        hint_item = self.get_hint()
        if hint_item:
            self.game_view.display_hint_popup(f"Essayez de faire ceci : '{hint_item.name}'.")
        else:
            self.game_view.display_hint_popup("Pas d'indice pour le moment...") # Note : ça ne devrait jamais arriver sauf si le joueur a tout débloqué


    def clear_all_draggable_items(self, event=None):
        """Supprime tous les items déplaçables de la zone de jeu."""
        for widget in self.game_view.winfo_children():
            if hasattr(widget, 'is_draggable') and widget.is_draggable:
                widget.destroy()


    def return_to_menu(self, event=None):
        """Sauvegarde la partie et retourne au menu principal."""
        self.game_model.write_save()
        self.global_controler.switch_to_menu(self.pseudo)
        
        
    def quit(self, event=None):
        """Sauvegarde la partie et quitte le jeu."""
        self.game_model.write_save()
        self.game_view.quit()
        
    def end_game(self) :
        """
        teste si la partie est finie

        Returns
        -------
        None.

        """
        score, total = self.get_score()
        if score == total :
            self.game_view.display_end_game()
        
if __name__ == "__main__":
    
    GameControler("..\\saves\\ln test\\test.csv")
