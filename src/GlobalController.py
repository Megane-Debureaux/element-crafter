from GameControler import GameControler
from MenuControler import MenuControler

class GlobalController:
    def __init__(self):
        self.current_controller = MenuControler(self)

    def switch_to_game(self, pseudo, save_path):
        self.current_controller.quit("<Button-1>")
        self.current_view = GameControler(self, pseudo, save_path)

    def switch_to_menu(self, pseudo):
        self.current_controller.quit()
        self.current_view = MenuControler(self, pseudo)