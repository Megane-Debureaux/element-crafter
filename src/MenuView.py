import tkinter as tk 
from tkinter.messagebox import showerror, showwarning, showinfo


class MenuView(tk.Tk) :
    """ 
    C'est l’interface graphique du menu principal lorsque l’on lance le jeu. La vue principale contient un titre, deux 
    RadioButton pour choisir le mode, une zone de saisie permettant d’entrer le nom d’utilisateur et une étiquette pour 
    l’indiquer. Il y a aussi un bouton pour quitter le jeu.
    
    Attributs : 
        title : titre de la fenêtre
        gamemode : mode de jeu choisi par l'utilisateur 
        username : nom de joueur choisi par l'utilisateur 
        cuurent_save : sauvegarde courente du jeu en cours
        menu_controler : controler issu de la classe MenuControler
        
    Méthodes : 
        create_widgets() : permet de créer et placer les widgets dans la fenetre
        display_choice_saves(self, event) : fonction callback qui affiche à l'utilisateur le choix de supprimer ou charger la sauvegarde
        display_list_saves(self, liste_sauvegardes) : Methode qui permet d'afficher les sauvegardes dans la fenetre
        new_game(self, event) :  fonction callback qui affiche une fenêtre permettant au joueur de choisir le nom de la sauvegarde
        get_gamemode(self, event) : fonction callback qui récupère les choix des radiobutton et affiche la GameView correspondante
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
        self.title = "Menu principal"
        self.titre.pack(side = tk.TOP)
        self.menu_controler = controler
        
        self.gamemode = tk.StringVar()
        self.username = tk.StringVar()
        
        self.current_save = ""
        
        
        
    def create_widgets(self):
        """
        Methode qui permet de creer et placer les widgets dans la fenetre.

        Returns
        -------
        None.

        """
        #bouton quitter en haut à gauche
        button_quit = tk.Button(text = "Quitter")
        button_quit.pack(side = tk.TOP, anchor = tk.E)
        button_quit.bind("<Button-1>", self.controler.quit)
        
        #étiquette joueur à gauche
        player_label = tk.Label(text = "Joueur : ")
        player_label.pack(side = tk.LEFT, anchor = tk.E)
        
        #zone de saisie joueur
        player_entry = tk.Entry()
        player_entry.pack(side = tk.RIGHT, anchor = tk.W )
        self.username = player_entry.get()
        
        #étiquette choix des modes
        modes_label = tk.Label(text = "Modes de jeu")
        modes_label.pack(side = tk.LEFT)
        
        #étiquette sauvegardes
        saves_label = tk.Label(text = "Sauvegardes")
        saves_label.pack(side = tk.RIGHT)
        
        #radiobutton classique
        radio_classic = tk.Radiobutton(text = "Mode Classique", variable = self.gamemode, value = "Classique")
        radio_classic.pack(tk.LEFT, anchor = tk.W)
        
        #radiobutton insa
        radio_insa = tk.Radiobutton(text = "Mode INSA", variable = self.gamemode, value = "INSA")
        radio_insa.pack(tk.LEFT, anchor = tk.W)
        
        #bouton choix de mode 
        choose_mode_button = tk.Button(text = "Choisir ce mode")
        choose_mode_button.pack(side = tk.BOTTOM)
        choose_mode_button.bind(self, get_gamemode)
        
        #bouton nouvelle partie
        new_game_button = tk.Button(text = "Nouvelle partie")
        new_game_button.pack(side = tk.BOTTOM)
        new_game_button.bind("<Button-1>", self.controler.create_new_save)
   
        
    
    def display_choice_saves(self, event):
        """
        Fonction callback qui affiche à l'utilisateur le choix de supprimer ou charger la sauvegarde'

        Parameters
        ----------
        event : TYPE evenement
            DESCRIPTION. clique sur une sauvegarde dans la liste deroulante 

        Returns
        -------
        None.

        """
        selected_save = listbox.curselection()
        #configurer la fenetre qui s'ouvre avec deux boutons : supprimer la sauvegarde ou charger la sauvegarde
        window_choice_save = tk.Toplevel()
        #message 
        message = tk.Entry(window_choice_save, text = "Que voulez-vous faire ?")
        message.pack(side = tk.TOP)
        #bouton supprimer la sauvegarde
        delete_button = tk.Button(window_choice_save, text = "Supprimer" )
        delete_button.pack(side = tk.LEFT)
        delete_button.bind("<Button-1>", self.controler.delete_save)
        #bouton charger
        save_button = tk.Button(window_choice_save, text = "Charger")
        save_button.pack(side = tk.RIGHT)
        save_button.bind("<Button-1>", self.controler.resume_save)
    
    
    def display_list_saves(self, liste_sauvegardes):
        """
        Methode qui permet d'afficher les sauvegardes dans le menu 

        Parameters
        ----------
        liste_sauvegardes : TYPE list
            DESCRIPTION. liste des sauvegardes

        Returns
        -------
        None.

        """
        #récupération de la liste des sauvegardes
        liste_saves = tk.Variable(value = liste_sauvegardes)
        
        #création d'une ListBox
        display_saves = tk.Listbox(listvariable = liste_saves)
        display_saves.pack(side = tk.RIGHT, fill = tk.BOTH, padx = 200, pady = 200, selectmode = tk.BROWSE)
       
        #lier ListBox à une sauvegarde choisie
        display_saves.bind("<ListboxSelect>", display_choice_saves)
        
        #barre de défilement
        scrollbar = tk.Scrollbar(orient = tk.VERTICAL, command = display_saves.yview)
        display_saves['yscrollcommand'] = scrollbar.set
    
    
    def new_game(self, event):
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
        window_choice = tk.Toplevel()
        #message 
        message = tk.Entry(window_choice, text = "Choissisez le nom de la partie")
        message.pack(side = tk.TOP)
        #zone de saisie
        zone = tk.Entry(window_choice)
        zone.pack(side = tk.TOP)
        new_save_name = zone.get()
        
        return new_save_name
        
    def get_gamemode(self, event):
        """
        Fonction callback qui récupère les choix des radiobutton et affiche la GameView correspondante

        Parameters
        ----------
        event : TYPE. evenement
            DESCRIPTION.Choix du radiobutton

        Returns
        -------
        None.

        """
        if self.gamemode.get() == "Classique" :
            self.controler.create_new_save()
        if self.gamemode.get() == "INSA":
            self.controler.create_new_save()
            


        
        