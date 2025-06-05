import os, csv
from MenuView import MenuView

class MenuControler:
    """
    Gère le menu principal, en particulier la gestion des sauvegardes (création, suppression, chargement, ...).
    Au moment de commencer une partie, il instancie un nouveau GameControler en lui passant le chemin de la sauvegarde.

    Attributs :
    ----------
    menu_view : MenuView
        Instance de la vue du menu associee a ce controleur.
    user_dir_path : str
        Chemin relatif menant a la sauvegarde courante (initialement au dossier des sauvegardes)
    user : str
        Pseudo de l'utilisateur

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
    cancel_new_game():
        Permet de fermer l'interface de création de nouvelle partie
    cancel_save_edition():
        Permet de fermer l'interface de chargement / suppression de sauvegarde
    back_to_main_menu():
        Renvoie a la fenetre principale du menu
    entry_modification_is_valid(content):
        Verifie la validite de la saisie de l'utilisateur, a chaque caractere ajoute
    entry_content_is_valid(content):
        Verifie si l'utilisateur a entre un nom de fichier/dossier valide (non vide)
    """

    def __init__(self, global_controler, username = None):
        """
        Initialise le controleur du menu

        Paramètres :
        ---------
        username : str, par défaut None
            pseudo de l'utilisateur utilisé pour ouvrir l'interface du menu
            Si c'est None, le menu est ouvert pour la première fois, il faut ouvrir la page permettant à l'utilisateur d'entrer son pseudo
            Sinon, on revient au menu à la fin d'une session de jeu, on ouvre la page contenant les sauvegardes de l'utilisateur
        """
        self.global_controler = global_controler
        self.user_dir_path = os.path.join("saves")
        self.menu_view = MenuView(self)

        self.menu_view.create_menu_view()
        self.user = username
        if self.user != None:
            self.load_saves("<Button-1>")
    
    def load_saves(self, event):
        """
        Charge et affiche la liste des sauvegardes disponibles.
        """
        if self.user == None:
            self.user = self.menu_view.player_entry.get()
        if self.entry_content_is_valid(self.user):
            self.user_dir_path = os.path.join(self.user_dir_path, self.user)
            saves_list = []
            if os.path.exists(self.user_dir_path):     # Verifier si l'utilisateur a deja un dossier de sauvegarde
                for file in os.listdir(self.user_dir_path):
                    saves_list.append(file)
            else:
                os.mkdir(self.user_dir_path)
            self.menu_view.create_widgets()
            self.menu_view.display_save_list(saves_list)
        else:
            self.user = None
            self.menu_view.display_entry_content_error()

    def delete_save(self, event):
        """
        Supprime une sauvegarde selectionnee.
        """
        file_name = self.menu_view.current_save
        self.menu_view.liste_sauvegardes.remove(file_name)
        path = os.path.join(self.user_dir_path, file_name)
        os.remove(path)
        self.menu_view.display_save_list(self.menu_view.liste_sauvegardes)
        
    
    def resume_save(self, event):
        """
        Reprend une partie a partir d'une sauvegarde selectionnee.
        """
        file_name = self.menu_view.current_save
        path = os.path.join(self.user_dir_path, file_name)
        self.global_controler.switch_to_game(self.user, path)
    
    def create_new_save(self, event):
        """
        Cree une nouvelle sauvegarde et lance une nouvelle partie.
        """
        zone_value = self.menu_view.zone.get()
        file_name = zone_value + ".csv"
        save_path = os.path.join(self.user_dir_path, file_name)
        if os.path.exists(save_path):
            self.menu_view.display_savename_error()
        elif not self.entry_content_is_valid(zone_value):
            self.menu_view.display_entry_content_error()
        else:
            gamemode = self.menu_view.gamemode.get()
            with open(save_path, 'w') as file:
                writer = csv.writer(file)
                writer.writerow([gamemode])
                file.close()
            self.global_controler.switch_to_game(self.user, save_path)
    
    def quit(self, event = "<Button-1>"):
        """
        Ferme la vue du menu.
        """
        self.menu_view.destroy()

    def cancel_new_game(self, event):
        """
        Ferme la fenetre de creation de nouvelle partie
        """
        self.menu_view.message.destroy()
        self.menu_view.zone.destroy()
        self.menu_view.validation_button.destroy()
        self.menu_view.cancel_button.destroy()
        self.menu_view.create_new_game_button()

    def cancel_save_edition(self, event):
        """
        Ferme la fenetre permettant de charger / supprimer une sauvegarde
        """
        self.menu_view.message_saves.destroy()
        self.menu_view.delete_button_saves.destroy()
        self.menu_view.cancel_button_saves.destroy()
        self.menu_view.save_button.destroy()
        self.menu_view.existing_loading_widgets = False

    def back_to_main_menu(self, event):
        """Renvoie a la fenetre principale du menu"""
        self.global_controler.switch_to_menu(None)

    def entry_modification_is_valid(self, content):
        """
        Verifie la validite de la saisie de l'utilisateur, a chaque caractere ajoute
        """
        invalid_caracters = ["<", ">", ":", '"', "/", "\\", "|", "?", "*"]
        is_valid = True
        for carac in content:
            if carac in invalid_caracters:
                is_valid = False
        return len(content) <= 20 and is_valid
    
    def entry_content_is_valid(self, content):
        """
        Verifie si l'utilisateur a entre un nom de fichier/dossier valide (non vide)
        """
        return len(content.strip()) >= 1