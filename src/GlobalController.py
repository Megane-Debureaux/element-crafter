from GameControler import GameControler
from MenuControler import MenuControler

class GlobalController:
    """
    Gere les controleurs, permettant de passer de l'un à l'autre (et evitant le probleme des importations circulaires en python)

    Attributs
    ---------
    current_controller : MenuControler ou GameControler
        Controleur actuel

    Methodes
    --------
    switch_to_game(pseudo, save_path)
        Bascule vers le controleur du jeu avec le pseudo et le chemin de sauvegarde donnes.
    switch_to_menu(pseudo)
        Bascule vers le controleur du menu avec le pseudo donne.
    """

    def __init__(self):
        """
        Initialise le GlobalController en affichant le menu principal.
        """
        self.current_controller = MenuControler(self)
        self.current_controller.menu_view.mainloop()

    def switch_to_game(self, pseudo, save_path):
        """
        Bascule vers le controleur du jeu.

        Parametres
        ----------
        pseudo : str
            Le pseudo de l'utilisateur.
        save_path : str
            Le chemin de la sauvegarde a charger.
        """
        self.current_controller.quit("<Button-1>")
        self.current_controller = GameControler(self, pseudo, save_path)
        self.current_controller.game_view.mainloop()

    def switch_to_menu(self, pseudo):
        """
        Bascule vers le controleur du menu principal.

        Parametres
        ----------
        pseudo : str
            Le pseudo de l'utilisateur.
        """
        self.current_controller.quit()
        self.current_controller = MenuControler(self, pseudo)
        self.current_controller.menu_view.mainloop()