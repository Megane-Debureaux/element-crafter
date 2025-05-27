from GameControler import GameControler
from MenuControler import MenuControler

class GlobalController:
    def __init__(self):
        self.current_controller = MenuControler(self)
        self.current_controller.menu_view.mainloop()

    def switch_to_game(self, pseudo, save_path):
        self.current_controller.quit("<Button-1>")
        self.current_controller = GameControler(self, pseudo, save_path)
        self.current_controller.game_view.mainloop()

    def switch_to_menu(self, pseudo):
        self.current_controller.quit()
        self.current_controller = MenuControler(self, pseudo)
        self.current_controller.menu_view.mainloop()