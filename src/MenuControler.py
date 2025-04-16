import os
import csv
from MenuView import MenuView
#from GameControler import GameControler

class MenuControler:
    """
    Gère le menu principal, en particulier la gestion des sauvegardes (création, suppression, chargement, ...).
    Au moment de commencer une partie, il instancie un nouveau GameControler en lui passant le chemin de la sauvegarde.

    Attributs :
    ----------
    menu_view : MenuView
        Instance de la vue du menu associee a ce controleur.
    save_path : str
        Chemin relatif menant a la sauvegarde courante (initialement au dossier des sauvegardes)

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
        self.user_path = "saves/"
        self.menu_view = MenuView(self)
        self.menu_view.mainloop()
    
    def load_saves(self, event):
        """
        Charge et affiche la liste des sauvegardes disponibles.
        """
        user = self.menu_view.player_entry.get()
        self.user_path = self.user_path + user
        saves_list = []
        if os.path.exists(self.user_path):
            for file in os.listdir(self.user_path):
                saves_list.append(file)
        else:
            os.mkdir(self.user_path)
        self.menu_view.create_widgets()
        print(saves_list)
        self.menu_view.display_save_list(saves_list)

    def delete_save(self, event):
        """
        Supprime une sauvegarde selectionnee.
        """
        file_name = self.menu_view.current_save
        path = self.user_path + "/" + file_name
        os.remove(path)
    
    def resume_save(self, event):
        """
        Reprend une partie a partir d'une sauvegarde selectionnee.
        """
        print("J'essaie de charger la partie")
        #game_controler = GameControler(self.user_path + self.menu_view.current_save[0])
    
    def create_new_save(self, event):
        """
        Cree une nouvelle sauvegarde et lance une nouvelle partie.
        """
        file_name = self.menu_view.zone.get() + ".csv"
        self.menu_view.window_choice.destroy()
        save_path = self.user_path + "/" + file_name
        print(save_path)
        if os.path.exists(save_path):
            #ici
            self.menu_view.new_game("<Button-1>")
        else:
            gamemode = self.menu_view.gamemode.get()
            with open(save_path, 'w') as file:
                writer = csv.writer(file)
                writer.writerow([gamemode])
                file.close()
            #game_controler = GameControler(save_path)
    
    def quit(self, event):
        """
        Ferme la vue du menu.
        """
        self.menu_view.destroy()
