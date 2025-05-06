from GameModel import GameModel
from GameView import GameView
from Item import Item

class GameControler:
    
    def __init__(self, save_path):
        
        self.game_model = GameModel(save_path)
        self.game_view = GameView()
        self.score = len(self.game_model.discovered_items)
    
    def change_score(self.score, GameModel):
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
        while score != len(self.game_model.)
        
        
        
        
    def get_merged_items(self, item_1, item_2):
        
        return item_1.merge_dict.get(item_2, None)  
        
        
    def update_items_list(self, item_1, item_2):
        
        result = self.get_merged_items(item_1, item_2)
        
        if  result != None:
            GameModel.unlock_item(result)
            
            GameView.refresh_items_list(result)
                
                       
    def find_useless_items():
        
        
    def get_hint():
        
        
    def return_to_menu():
        