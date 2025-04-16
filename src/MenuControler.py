import os
from MenuView import MenuView
from GameControler import GameControler

class MenuControler:
    def __init__(self):
        self.menu_view = MenuView(self)
    
    def load_saves(self):
        saves_list = []
        for file in os.listdir("saves"):
            saves_list.append(file)
        self.menu_view.display_save_list(saves_list)

    def delete_save(self):
        file_name = self.menu_view.current_save
        path = "saves/" + file_name
        os.remove(path)
    
    def resume_save(self):
        game_controler = GameControler("saves/"+self.menu_view.current_save)
    
    def create_new_save(self):
        save_path = "saves/" + self.menu_view.new_save_name + ".csv"
        while os.path.exists(save_path):
            self.menu_view.new_game("<Button-1>")
            save_path = "saves/" + self.menu_view.new_save_name + ".csv"
        save = open(save_path, 'w')
        save.close()
        game_controler = GameControler(save_path)
    
    def quit(self):
        self.menu_view.destroy()
        
        
