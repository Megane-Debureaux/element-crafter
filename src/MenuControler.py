import os

class MenuControler:
    def __init__(self):
        self.menu_view = MenuView()
    
    def load_saves(self):
        saves_list = []
        for file in os.listdir():
            saves_list.append(file)
        self.menu_view.display_save_list(saves_list)

    def dele