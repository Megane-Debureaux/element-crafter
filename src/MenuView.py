import tkinter as tk 
from tkinter.messagebox import showerror, showwarning, showinfo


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
        self.title("Menu principal")

        title = tk.Label(text = "Menu principal")
        title.pack(side = tk.TOP)
        self.controler = controler
        self.geometry("500x500")
        
        self.gamemode = tk.StringVar()
        self.gamemode.initialize("Classique")
        
        self.current_save = ""
        
        self.frame = tk.Frame()
        self.frame.pack(expand = True)   
        #étiquette joueur 
        self.player_label = tk.Label(text = "Joueur : ")
        self.player_label.grid(in_ = self.frame, row = 0, column = 0, columnspan = 2)
        
        #zone de saisie joueur
        self.player_entry = tk.Entry()
        self.player_entry.grid(in_ = self.frame, row = 0, column = 2)
        
        #bouton valider
        self.valid_button = tk.Button(text = "Valider")
        self.valid_button.grid(in_ = self.frame, row = 0, column = 3, columnspan = 2)
        self.valid_button.bind("<Button-1>", self.controler.load_saves)
        
        
        
    def create_widgets(self):
        """
        Methode qui permet de creer et placer les widgets dans la fenetre.

        Returns
        -------
        None.

        """
        self.player_label.destroy()
        self.player_entry.destroy()
        self.valid_button.destroy()
        
        #bouton quitter en haut à gauche
        button_quit = tk.Button(text = "Quitter")
        button_quit.pack(side = tk.TOP, anchor = tk.E)
        button_quit.bind("<Button-1>", self.controler.quit)
        
        
        #étiquette choix des modes
        frame_modes = tk.Frame()
        frame_modes.pack(expand = True, side = tk.LEFT)
        modes_label = tk.Label(text = "Modes de jeu")
        modes_label.grid(in_ = frame_modes, row = 0, column = 0)
        
        #étiquette sauvegardes
        saves_label = tk.Label(text = "Sauvegardes")
        saves_label.pack(side = tk.RIGHT)
        
        #radiobutton classique
        radio_classic = tk.Radiobutton(text = "Mode Classique", variable = self.gamemode, value = "Classique")
        radio_classic.grid(in_ = frame_modes, row = 2, column = 0)
        
        #radiobutton insa
        radio_insa = tk.Radiobutton(text = "Mode INSA", variable = self.gamemode, value = "INSA")
        radio_insa.grid(in_ = frame_modes, row = 4, column = 0)
        
        #bouton nouvelle partie
        new_game_button = tk.Button(text = "Nouvelle partie")
        new_game_button.pack(side = tk.BOTTOM)
        new_game_button.bind("<Button-1>", self.display_savename_window)
   
        
    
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
        index = int(self.display_saves.curselection()[0])
        self.current_save = self.liste_sauvegardes[index]
        
        # Configurer la fenetre qui s'ouvre avec deux boutons : supprimer la sauvegarde ou charger la sauvegarde
        self.window_choice_save = tk.Toplevel()
        self.window_choice_save.geometry("500x500")
        
        # Message 
        message = tk.Label(self.window_choice_save, text="Que voulez-vous faire ?")
        message.pack(side=tk.TOP)
       
        # Bouton supprimer la sauvegarde
        delete_button = tk.Button(self.window_choice_save, text="Supprimer")
        delete_button.pack(side=tk.LEFT)
        delete_button.bind("<Button-1>", self.controler.delete_save)
       
        # Bouton charger
        save_button = tk.Button(self.window_choice_save, text="Charger")
        save_button.pack(side=tk.RIGHT)
        save_button.bind("<Button-1>", self.controler.resume_save)
        
        #bouton annuler 
        cancel_button = tk.Button(self.window_choice_save, text = "Annuler")
        cancel_button.pack(side = tk.BOTTOM)
        cancel_button.bind('<Button-1>', self.controler.cancel_save_edition)

    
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
        self.display_saves = tk.Listbox(selectmode=tk.SINGLE)
        self.display_saves.pack(side=tk.RIGHT, fill=tk.BOTH, padx=200, pady=200)
        
        # Ajouter les sauvegardes
        for save in liste_sauvegardes:
            self.display_saves.insert(tk.END, save)
        
        # Lier ListBox a une sauvegarde choisie
        self.display_saves.bind("<<ListboxSelect>>", self.display_choice_saves)
        
        # Barre de defilement
        scrollbar = tk.Scrollbar(orient=tk.VERTICAL, command=self.display_saves.yview)
        self.display_saves['yscrollcommand'] = scrollbar.set
        scrollbar.pack(side = tk.RIGHT)
    
    
    def display_savename_window(self, event):
        """
        Fonction callback qui affiche une fenêtre permettant au joueur de choisir le nom de la sauvegarde

        Parameters
        ----------
        event : TYPE évènement
            DESCRIPTION. clique gauche sur le bouton "nouvelle partie"

        Returns
        -------
        new_save_name : TYPE. string
            DESCRIPTION. Nom de la sauvegarde lorsque le joueur commence une nouvelle partie.

        """
        #création de la fenêtre
        self.window_choice = tk.Toplevel()
        self.window_choice.geometry("500x500")
        
        #message 
        message = tk.Label(self.window_choice, text = "Choissisez le nom de la partie")
        message.pack()
        
        #zone de saisie
        self.zone = tk.Entry(self.window_choice)
        self.zone.pack()
        
        #bouton_valider
        validation_button = tk.Button(self.window_choice, text = 'Valider')
        validation_button.pack(side = tk.RIGHT)
        validation_button.bind("<Button-1>", self.controler.create_new_save)
        
        #bouton annuler
        cancel_button = tk.Button(self.window_choice, text = "Annuler")
        cancel_button.pack(side = tk.LEFT)
        cancel_button.bind('<Button-1>', self.controler.cancel_new_game)
        
   
    def display_savename_error(self):
        """
        Affiche une box de message d'erreur si le nom de partie existe déjà

        Returns
        -------
        None.

        """
        tk.messagebox.showwarning("Erreur", "Ce nom de partie existe déjà, veuillez en choisir un nouveau.")
        