import tkinter as tk 
from tkinter.messagebox import showerror, showwarning, showinfo
from tkinter import font
import pyglet
import os


class MenuView(tk.Tk) :
    """ 
    C'est l'interface graphique du menu principal lorsque l'on lance le jeu. La vue principale contient un titre, deux 
    RadioButton pour choisir le mode, une zone de saisie permettant d'entrer le nom d'utilisateur et une étiquette pour 
    l'indiquer. Il y a aussi un bouton pour quitter le jeu.
    
    Attributs : 
        title : titre de la fenêtre
        gamemode : mode de jeu choisi par l'utilisateur 
        current_save : sauvegarde courente du jeu en cours
        menu_controler : controler issu de la classe MenuControler
        frame : zone de mise en forme de l'interface pour insérer le nom du joueur
        player_label : étiquette joueur
        player_entry : zone de saisie du nom du joueur
        valid_button : bouton valider
        liste_sauvegardes : liste des sauvegardes de jeu 
        display_saves : lisbox qui permet d'afficher les sauvegardes dans le menu principal
        window_choice : fenetre permettant au joueur de choisir le nom de la sauvegarde
        zone : zone de saisie dans laquelle le joueur entre le nom de la sauvegarde
        window_choice_save : fenetre qui permet à l'utilisateur de choisir de charger ou supprimer la sauvegarde sélectionnée'
        
        
        
    Méthodes : 
        create_widgets() : permet de créer et placer les widgets dans la fenetre
        display_choice_saves(self, event) : fonction callback qui affiche à l'utilisateur le choix de supprimer ou charger la sauvegarde
        display_list_saves(self, liste_sauvegardes) : Methode qui permet d'afficher les sauvegardes dans la fenetre
        display_savename_window(self, event) :  fonction callback qui affiche une fenêtre permettant au joueur de choisir le nom de la sauvegarde
        display_savename_error() : Affiche une boite de message d'erreur si le nom de partie existe déjà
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
        super().__init__()

        self.controler = controler
        self.geometry("2000x1000")
        self.configure(bg = 'white')
        
        self.gamemode = tk.StringVar()
        self.gamemode.initialize("Classique")
        
        self.current_save = ""
        
        #Enregistrement d'une fonction de validation des entrees a laquelle on passe %P la valeur de l'entree après changement
        self.validate_command = self.register(self.controler.entry_modification_is_valid),"%P" 
        
        
    def create_menu_view(self):
        """
        Construit la première fenêtre dans laquelle l'utilisateur entre son nom de joueur'

        Returns
        -------
        None.

        """
        #title_font_path = os.path.join('assets','font', 'Boogaloo.ttf')
        #pyglet.font.add_file(title_font_path)
        
        #Définition des polices
        self.corps = font.Font(family = "Cascadia Code", size = 20)
        self.main_title = font.Font(family = "Boogaloo", size = 42)
        
        #à choisir
        self.main_title = font.Font(family = 'Gabriola', size = 42, weight = 'bold')
        #self.main_title = font.Font(family = 'Impact', size = 42, weight = 'bold')
        
        #bouton quitter en haut à gauche
        button_quit = tk.Button(text = "Quitter", fg = "white", font = self.corps, bg = "#ff7171")
        button_quit.pack(side = tk.TOP, fill = tk.BOTH)
        button_quit.bind("<Button-1>", self.controler.quit)
        
        #titre Menu Principal
        self.title("Menu principal")
        title = tk.Label(text = "Menu principal", font = self.main_title, bg = 'white')
        title.pack(side = tk.TOP, pady = 60)
        
        
        #frame avec étiquette joueur, nom joueur et bouton valider
        self.frame = tk.Frame(bg = 'white')
        self.frame.pack(expand = True) 
        
        #étiquette joueur 
        self.player_label = tk.Label(text = "Joueur : ", font = self.corps, bg = 'white')
        self.player_label.grid(in_ = self.frame, row = 0, column = 0, columnspan = 2)
        
        #zone de saisie joueur
        self.player_entry = tk.Entry(validate = "key", validatecommand = self.validate_command, font = self.corps, borderwidth = 2)
        self.player_entry.grid(in_ = self.frame, row = 0, column = 2, rowspan = 2)
        
        #bouton valider
        self.valid_button = tk.Button(text = "Valider", font = self.corps, relief="ridge", bg = '#c6ff97')
        self.valid_button.grid(in_ = self.frame, row = 0, column = 3, columnspan = 2, padx = 20)
        self.valid_button.bind("<Button-1>", self.controler.load_saves)
        
        
        
    def create_widgets(self):
        """
        Methode qui permet de creer et placer les widgets dans la fenetre.

        Returns
        -------
        None.

        """
        self.frame.destroy()
        
        # un frame à gauche de la fenêtre
        self.frame_modes = tk.Frame(width = 300, height = 550, bg = 'white')
        self.frame_modes.pack(side = tk.LEFT, anchor = tk.CENTER, expand = 1, padx = 10)

        #un frame à droite de la fenêtre
        self.frame_saves = tk.Frame(width = 300, height = 550, bg = 'white')
        self.frame_saves.pack(side = tk.RIGHT, anchor = tk.CENTER, expand = 1)
        
        
          #etiquette sauvegardes
        saves_label = tk.Label(text = "Sauvegardes", font = self.corps, bg = 'white')
        saves_label.grid(in_ = self.frame_saves, row = 0, column = 1, columnspan = 2)
        
         #etiquette modes de jeu
        modes_label = tk.Label(text = "Modes de jeu", font = self.corps, bg = 'white')
        modes_label.grid(in_ = self.frame_modes, row = 0, column = 1, columnspan = 2)
        
        #radiobutton classique
        radio_classic = tk.Radiobutton(text = "Mode Classique", variable = self.gamemode, value = "Classique", font = self.corps, bg = 'white')
        radio_classic.grid(in_ = self.frame_modes, row = 2, column = 1, sticky = tk.W)
        
        #radiobutton insa
        radio_insa = tk.Radiobutton(text = "Mode INSA", variable = self.gamemode, value = "INSA", font = self.corps, bg = 'white')
        radio_insa.grid(in_ = self.frame_modes, row = 4, column = 1, sticky = tk.W)
        
        #bouton nouvelle partie
        self.new_game_button = tk.Button(text = "Nouvelle partie", font = self.corps, bg = '#ade4ff')
        self.new_game_button.grid(in_ = self.frame_modes, row = 6, column = 1, columnspan = 2)
        self.new_game_button.bind("<Button-1>", self.display_savename_window)
   
    
    def display_choice_saves(self, event):
        """
        Fonction callback qui affiche a l'utilisateur le choix de supprimer ou charger la sauvegarde.

        Parameters
        ----------
        event : TYPE evenement
            DESCRIPTION. clique sur une sauvegarde dans la liste deroulante 

        Returns
        -------
        None.

        """
        # Mise a jour de current_save
        index = self.display_saves.curselection()[0]
        self.current_save = self.liste_sauvegardes[index]

        # Message 
        self.message_saves = tk.Label(text="Que voulez-vous faire ?", font = self.corps, bg = 'white')
        self.message_saves.grid(in_ = self.frame_saves, row = 10, column = 1, columnspan = 2)
       
        # Bouton supprimer la sauvegarde
        self.delete_button_saves = tk.Button(text="Supprimer", font = self.corps, bg = '#ff2926')
        self.delete_button_saves.grid(in_ = self.frame_saves, row = 12, column = 0)
        self.delete_button_saves.bind("<Button-1>", self.controler.delete_save)
            #fonction callback doit recharger la page pour que la sauvegarde disparaisse de la listbox
       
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
        Methode qui permet d'afficher les sauvegardes dans le menu.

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

        # Creation d'une ListBox
        self.display_saves = tk.Listbox(selectmode = tk.SINGLE, borderwidth = 2)
        self.display_saves.grid(in_ = self.frame_saves, row = 2, column = 0, columnspan = 5)
        
        
        # Ajouter les sauvegardes
        for save in liste_sauvegardes:
            self.display_saves.insert(tk.END, save)
        
        # Lier ListBox a une sauvegarde choisie
        self.display_saves.bind("<<ListboxSelect>>", self.display_choice_saves)

        # Barre de defilement
        #scrollbar = tk.Scrollbar(orient=tk.VERTICAL, command=self.display_saves.yview)
        #self.display_saves['yscrollcommand'] = scrollbar.set
        #scrollbar.grid(in_ = self.frame_saves, row = 2, column = 6)
    
    
    def display_savename_window(self, event):
        """
        Fonction callback qui affiche les widgets permettant au joueur de choisir le nom de la sauvegarde/de la partie

        Parameters
        ----------
        event : TYPE évènement
            DESCRIPTION. clique gauche sur le bouton "nouvelle partie"

        Returns
        -------
        new_save_name : TYPE. string
            DESCRIPTION. Nom de la sauvegarde lorsque le joueur commence une nouvelle partie.

        """
        #destruction du bouton "nouvelle partie"
        self.new_game_button.destroy()
        
        #message 
        self.message = tk.Label( text = "Choissisez le nom de la partie", font = self.corps, bg = 'white')
        self.message.grid(in_ = self.frame_modes, row = 8, column = 1, columnspan = 2)
        
        #zone de saisie
        self.zone = tk.Entry(self.frame_modes, validate = "key", validatecommand = self.validate_command, borderwidth = 2)
        self.zone.grid(in_ = self.frame_modes, row = 10, column = 1, columnspan = 2)
        
        #bouton_valider
        self.validation_button = tk.Button(self.frame_modes, text = 'Valider', font = self.corps, bg = '#c6ff97')
        self.validation_button.grid(in_ = self.frame_modes, row = 12, column = 4)
        self.validation_button.bind("<Button-1>", self.controler.create_new_save)
        
        #bouton annuler
        self.cancel_button = tk.Button(self.frame_modes, text = "Annuler", font = self.corps, bg = "#fff5bc")
        self.cancel_button.grid(in_ = self.frame_modes, row = 12, column = 0)
        self.cancel_button.bind('<Button-1>', self.controler.cancel_new_game)
        
    
    def create_new_game_button(self):
        """
        méthode qui permet de recréer le bouton "nouvelle partie" après avoir cliqué sur "annuler"

        Returns
        -------
        None.

        """
        self.new_game_button = tk.Button(text = "Nouvelle partie", font = self.corps, bg = '#ade4ff')
        self.new_game_button.grid(in_ = self.frame_modes, row = 6, column = 1, columnspan = 2)
        self.new_game_button.bind("<Button-1>", self.display_savename_window)
        
   
    def display_savename_error(self):
        """
        Affiche une box de message d'erreur si le nom de partie existe déjà

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Ce nom de partie existe déjà, veuillez en choisir un nouveau.")
        
    def display_entry_content_error(self):
        """
        Affiche une box de message d'erreur si le nom de joueur ou de partie est vide/rempli d'espace

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Veuillez entrer un nom valide (comportant au moins une lettre)")
        
    def display_wrong_working_directory(self):
        """
        Affiche une box de message d'erreur si l'utilisateur exécute le programme depuis le mauvais répertoire

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Pour jouer, veuillez exécuter le programme depuis la racine du projet")
        
