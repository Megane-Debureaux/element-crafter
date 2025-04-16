import os
from MenuView import MenuView
from GameControler import GameControler

class MenuControler:
    """
    Gère le menu principal, en particulier la gestion des sauvegardes (création, suppression, chargement, ...).
    Au moment de commencer une partie, il instancie un nouveau GameControler en lui passant le chemin de la sauvegarde.

    Attributs :
    ----------
    menu_view : MenuView
        Instance de la vue du menu associee a ce controleur.

    Methodes :
    ---------
    load_saves():
        Charge la liste des parties déjà sauvegardées par le joueur, pour qu'il puisse en reprendre une
    delete_save():
        Permet de supprimer une partie sauvegardée
    resume_save():
        Permet de charger une sauvegarde existante.
    create_new_save():
        Change de vue et initialise un game_controler avec le bon mode de jeu
    quit():
        Permet de quitter le jeu
    """

    def __init__(self):
        """
        Initialise le controleur du menu.
        """
        self.menu_view = MenuView(self)
    
    def load_saves(self):
        """
        Charge et affiche la liste des sauvegardes disponibles.
        """
        saves_list = []
        for file in os.listdir("saves"):
            saves_list.append(file)
        self.menu_view.display_save_list(saves_list)

    def delete_save(self):
        """
        Supprime une sauvegarde selectionnee.
        """
        file_name = self.menu_view.current_save
        path = "saves/" + file_name
        os.remove(path)
    
    def resume_save(self):
        """
        Reprend une partie a partir d'une sauvegarde selectionnee.
        """
        game_controler = GameControler("saves/" + self.menu_view.current_save)
    
    def create_new_save(self):
        """
        Cree une nouvelle sauvegarde et lance une nouvelle partie.
        """
        save_path = "saves/" + self.menu_view.new_save_name + ".csv"
        while os.path.exists(save_path):
            self.menu_view.new_game("<Button-1>")
            save_path = "saves/" + self.menu_view.new_save_name + ".csv"
        save = open(save_path, 'w')
        save.close()
        game_controler = GameControler(save_path)
    
    def quit(self):
        """
        Ferme la vue du menu.
        """
        self.menu_view.destroy()

