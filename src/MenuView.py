import tkinter as tk 
from tkinter.messagebox import showerror, showwarning, showinfo
from tkinter import font
import os


class MenuView(tk.Tk) :
    """ 
    C'est l'interface graphique du menu principal lorsque l'on lance le jeu. Il permet d'enregistrer les joueurs, de lancer ou de charger des parties et de gérer les parties sauvegardées.
    
    Attributs : 
        title : titre de la fenêtre
        gamemode : mode de jeu choisi par l'utilisateur 
        current_save : sauvegarde sélectionnée dans la listbox
        controler : controler issu de la classe MenuControler
        validate_command : validation des entrees a laquelle on passe %P la valeur de l'entree après changement
        corps : police pour le corps du menu
        main_title : police pour le titre principal du menu
        frame : zone contenant les widget permettant l'identification du joueur à l'ouverture du MenuView
        frame_saves : zone contenant la liste déroulante et les widgets permettant de gérer les choix concernants les sauvegardes
        frame_modes : zone contenant les widgets permettant de gérer les choix de mode de jeu
        display_saves : liste déroulante des sauvegardes du joueur
        existing_loading_widgets : la valeur de cet attribut permet de savoir si un widget existe odéjà ou pas
       
        certains widgets sont passés en attributs pour permettre leur gestion par le controler
        
        
        
    Méthodes : 
        create_menu_view() : Construit la première fenêtre dans laquelle l'utilisateur s'identifie
        create_widgets() : Methode qui permet de creer et placer les widgets dans la fenetre de Menu principal.
        display_choice_saves() : Méthode callback qui permet a l'utilisateur de supprimer ou charger la sauvegarde sélectionnée.
        display_save_list() : Methode qui permet d'afficher les sauvegardes dans le menu sous forme de liste déroulante.
        display_savename_window() : Méthode callback qui affiche les widgets permettant au joueur de choisir le nom de la sauvegarde/de la partie
        create_new_game_button() : Méthode qui permet de recréer le bouton "nouvelle partie" après avoir cliqué sur "annuler"
        display_savename_error() : Méthode qui affiche une boîte de message d'erreur si le nom de partie saisi existe déjà
        display_entry_content_error() : Méthode qui affiche une boîte de message d'erreur si le nom de joueur ou de partie est vide/rempli d'espace
        display_wrong_working_directory() : Méthode qui affiche une boîte de message d'erreur si l'utilisateur exécute le programme depuis le mauvais répertoire
        
    """ 
    
    def __init__(self, controler) :
        """
        Constructeur de la classe MenuView. Definit les attributs de la classe et herite de tkinter.
        Parameters
        ----------
        controler : TYPE objet de la classe MenuControler
            DESCRIPTION. Controleur de MenuControler qui permet de lier l'interface graphique et le controleur'

        Returns
        -------
        None.

        """
        #héritage de tkinter
        super().__init__()
        
        #initialisation d'un controler et de la fenêtre (dimension, couleur)
        self.controler = controler
        self.geometry("1600x900")
        self.bg = '#d6fcff'
        self.configure(bg = self.bg)
        
        #initialisation d'attributs pour les choix des radiobuttons 
        self.gamemode = tk.StringVar()
        self.gamemode.initialize("Classique")
        
        #initialisation d'un attribut qui stocke la sauvegarde sélectionnée dans la listbox
        self.current_save = ""
        
        #Enregistrement d'une fonction de validation des entrees a laquelle on passe %P la valeur de l'entree après changement
        #Enregistrement d'une fonction dont le paramètre %P correspond à la variable après modification (mise à jour d'un widget entry)
        self.validate_command = self.register(self.controler.entry_modification_is_valid),"%P" 
        
        #initialisation d'un attribut dont la valeur permet de savoir si un widget existe déjà
        self.existing_loading_widgets = False
        
        
    def create_menu_view(self):
        """
        Construit la première fenêtre dans laquelle l'utilisateur s'identifie

        Returns
        -------
        None.

        """
        #Définition des polices
        self.corps = font.Font(family = "Cascadia Code", size = 20)
        self.main_title = font.Font(family = 'Gabriola', size = 42, weight = 'bold')
        self.tuto_title = font.Font(family = 'Gabriola', size = 30, weight = 'bold')
        
        #frame avec boutons quitter et retour
        self.back_frame = tk.Frame(width = 300, height = 550, bg = self.bg)
        self.back_frame.pack(side = tk.TOP, anchor = tk.W)
        
        #bouton quitter en haut à gauche
        button_quit = tk.Button(text = "Quitter", font = self.corps, bg = "#ff7171")
        button_quit.pack(in_ = self.back_frame, side = tk.LEFT)
        button_quit.bind("<Button-1>", self.controler.quit)
        
        #titre Menu Principal
        self.title("Menu principal")
        title = tk.Label(text = "Menu principal", font = self.main_title, bg = self.bg,  pady = 40)
        title.pack(side = tk.TOP)
        
        #frame contenant étiquette joueur, nom joueur et bouton valider
        self.frame = tk.Frame(bg = self.bg)
        self.frame.pack() 
        
        #tuto d'utilisation
        tuto_main = "Tuto d'utilisation"
        tuto_main = tk.Label(text = tuto_main, font = self.tuto_title, bg = self.bg)
        tuto_main.grid(in_ = self.frame, row = 0, column = 0, columnspan = 3)
        
        tuto_string = "Bienvenue ! Entre ton pseudo ci-dessous !\nPour jouer, \
tu disposes de quatre éléments de base.\nPour en créer des nouveaux, \
il faut les fusionner, en les plaçant les uns sur les autres !\n \
Voyons si tu peux tous les découvrir ! \n"
        tuto = tk.Label(text = tuto_string, font = self.corps, bg = self.bg)
        tuto.grid(in_ = self.frame, row = 1, column = 0,columnspan = 3, pady = 20)
        
        #étiquette joueur 
        self.player_label = tk.Label(text = "Joueur : ", font = self.corps, bg = self.bg)
        self.player_label.grid(in_ = self.frame, row = 2, column = 0, sticky = tk.E)
        
        #zone de saisie joueur
        self.player_entry = tk.Entry(validate = "key", validatecommand = self.validate_command, font = self.corps, borderwidth = 2)
        self.player_entry.grid(in_ = self.frame, row = 2, column = 1)
        
        #bouton valider
        self.valid_button = tk.Button(text = "Valider", font = self.corps, relief="ridge", bg = '#c6ff97', activebackground='#c6ff97')
        #le paramètres activebackground permet de garder le bouton vert, même après les appels de méthodes de messagebox
        self.valid_button.grid(in_ = self.frame, row = 2, column = 2, sticky = tk.W)
        self.valid_button.bind("<Button-1>", self.controler.load_saves)
        
        
    def create_widgets(self):
        """
        Methode qui permet de creer et placer les widgets dans la fenetre de Menu principal.

        Returns
        -------
        None.

        """
        #destruction de la frame initiale dans laquelle le joueur s'identifie
        self.frame.destroy()
        
        #bouton retour 
        back_button = tk.Button(text = "Retour", font = self.corps, bg = "#fff5bc")
        back_button.pack(in_ = self.back_frame, side = tk.TOP, anchor = tk.W, padx = 10)
        back_button.bind("<Button-1>", self.controler.back_to_main_menu)
        #à bind 
        
        #création d'un frame à gauche de la fenêtre
        self.frame_modes = tk.Frame(width = 300, height = 550, bg = self.bg)
        self.frame_modes.pack(side = tk.LEFT, anchor = tk.CENTER, expand = 1, padx = 10)

        #création d'un frame à droite de la fenêtre
        self.frame_saves = tk.Frame(width = 300, height = 550, bg = self.bg)
        self.frame_saves.pack(side = tk.RIGHT, anchor = tk.CENTER, expand = 1)
        
          #etiquette sauvegardes
        saves_label = tk.Label(text = "Sauvegardes", font = self.corps, bg = self.bg)
        saves_label.grid(in_ = self.frame_saves, row = 0, column = 1, columnspan = 2)
        
         #etiquette modes de jeu
        modes_label = tk.Label(text = "Modes de jeu", font = self.corps, bg = self.bg)
        modes_label.grid(in_ = self.frame_modes, row = 0, column = 1, columnspan = 2)
        
        #radiobutton classique
        radio_classic = tk.Radiobutton(text = "Mode Classique", variable = self.gamemode, value = "Classique", font = self.corps, bg = self.bg)
        radio_classic.grid(in_ = self.frame_modes, row = 2, column = 1, sticky = tk.W)
        
        #radiobutton insa
        radio_insa = tk.Radiobutton(text = "Mode INSA", variable = self.gamemode, value = "INSA", font = self.corps, bg = self.bg)
        radio_insa.grid(in_ = self.frame_modes, row = 4, column = 1, sticky = tk.W)
        
        #bouton nouvelle partie
        self.new_game_button = tk.Button(text = "Nouvelle partie", font = self.corps, bg = '#ade4ff')
        self.new_game_button.grid(in_ = self.frame_modes, row = 6, column = 1, columnspan = 2)
        self.new_game_button.bind("<Button-1>", self.display_savename_window)
   
    
    def display_choice_saves(self, event):
        """
        Méthode callback qui permet a l'utilisateur de supprimer ou charger la sauvegarde sélectionnée.

        Parameters
        ----------
        event : TYPE evenement
            DESCRIPTION. clique sur une sauvegarde dans la liste deroulante 

        Returns
        -------
        None.

        """
        #Récupère les indices des éléments sélectionnés
        index = self.display_saves.curselection()[0]
        
        #Mise a jour de current_save
        self.current_save = self.liste_sauvegardes[index]
        
        if not self.existing_loading_widgets :
            
            self.existing_loading_widgets = True

            # Message 
            self.message_saves = tk.Label(text="Que voulez-vous faire ?", font = self.corps, bg = self.bg)
            self.message_saves.grid(in_ = self.frame_saves, row = 10, column = 1, columnspan = 2)
       
            # Bouton supprimer la sauvegarde
            self.delete_button_saves = tk.Button(text="Supprimer", font = self.corps, bg = '#ff2926')
            self.delete_button_saves.grid(in_ = self.frame_saves, row = 12, column = 0)
            self.delete_button_saves.bind("<Button-1>", self.controler.delete_save)
       
            # Bouton charger
            self.save_button = tk.Button(text="Charger", font = self.corps, bg = '#ade4ff')
            self.save_button.grid(in_ = self.frame_saves, row = 12, column = 3)
            self.save_button.bind("<Button-1>", self.controler.resume_save)
        
            #bouton annuler 
            self.cancel_button_saves = tk.Button(text = "Annuler", font = self.corps, bg = "#fff5bc")
            self.cancel_button_saves.grid(in_ = self.frame_saves, row = 14, column = 1, columnspan = 2)
            self.cancel_button_saves.bind('<Button-1>', self.controler.cancel_save_edition)

    def display_save_list(self, liste_sauvegardes):
        """
        Methode qui permet d'afficher les sauvegardes dans le menu sous forme de liste déroulante.

        Parameters
        ----------
        liste_sauvegardes : TYPE list
            DESCRIPTION. liste des sauvegardes

        Returns
        -------
        None.

        """
        # Recuperation de la liste des sauvegardes
        self.liste_sauvegardes = liste_sauvegardes
        
        #police dans la listbox
        font_listbox = font.Font(family = "Cascadia Code", size = 12)

        # Creation d'une ListBox
        self.display_saves = tk.Listbox(selectmode = tk.SINGLE, borderwidth = 2, font = font_listbox)
        self.display_saves.grid(in_ = self.frame_saves, row = 2, column = 0, columnspan = 5)
        
        
        # Ajouter les sauvegardes
        for save in liste_sauvegardes:
            self.display_saves.insert(tk.END, save) #ajout du nom de la sauvegarde dans la liste
        
        # Lier ListBox a une sauvegarde choisie
        self.display_saves.bind("<<ListboxSelect>>", self.display_choice_saves)

    
    def display_savename_window(self, event):
        """
        Méthode callback qui affiche les widgets permettant au joueur de choisir le nom de la sauvegarde/de la partie

        Parameters
        ----------
        event : TYPE évènement
            DESCRIPTION. clique gauche sur le bouton "nouvelle partie"

        Returns
        -------
        None

        """
        #destruction du bouton "nouvelle partie"
        self.new_game_button.destroy()
        
        #message 
        self.message = tk.Label( text = "Choissisez le nom de la partie", font = self.corps, bg = self.bg)
        self.message.grid(in_ = self.frame_modes, row = 8, column = 1, columnspan = 2)
        
        #zone de saisie
        self.zone = tk.Entry(self.frame_modes, validate = "key", validatecommand = self.validate_command, borderwidth = 2, font = self.corps)
        self.zone.grid(in_ = self.frame_modes, row = 10, column = 1, columnspan = 2)
        
        #bouton_valider
        self.validation_button = tk.Button(self.frame_modes, text = 'Valider', font = self.corps, bg = '#c6ff97', activebackground='#c6ff97')
        self.validation_button.grid(in_ = self.frame_modes, row = 12, column = 4)
        self.validation_button.bind("<Button-1>", self.controler.create_new_save)
        
        #bouton annuler
        self.cancel_button = tk.Button(self.frame_modes, text = "Annuler", font = self.corps, bg = "#fff5bc")
        self.cancel_button.grid(in_ = self.frame_modes, row = 12, column = 0)
        self.cancel_button.bind('<Button-1>', self.controler.cancel_new_game)
        
    
    def create_new_game_button(self):
        """
        Méthode qui permet de recréer le bouton "nouvelle partie" après avoir cliqué sur "annuler"

        Returns
        -------
        None.

        """
        self.new_game_button = tk.Button(text = "Nouvelle partie", font = self.corps, bg = '#ade4ff')
        self.new_game_button.grid(in_ = self.frame_modes, row = 6, column = 1, columnspan = 2)
        self.new_game_button.bind("<Button-1>", self.display_savename_window)
        
   
    def display_savename_error(self):
        """
        Affiche une boîte de message d'erreur si le nom de partie saisi existe déjà

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Ce nom de partie existe déjà, veuillez en choisir un nouveau.")
        
    def display_entry_content_error(self):
        """
        Affiche une boîte de message d'erreur si le nom de joueur ou de partie est vide/rempli d'espace

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Veuillez entrer un nom valide (comportant au moins une lettre)")
        
        
    def display_wrong_working_directory(self):
        """
        Affiche une boîte de message d'erreur si l'utilisateur exécute le programme depuis le mauvais répertoire

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Pour jouer, veuillez exécuter le programme depuis la racine du projet")
        
