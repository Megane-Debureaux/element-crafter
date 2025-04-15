import tkinter as tk 

class MenuView(tk.Tk) :
    
    def __init__(self, title, controler) :
        super().__init__()
        self.title = title
        self.menu_controler = controler
        
        self.gamemode = tk.StringVar()
        self.username = tk.StringVar()
        
        self.titre.pack(side = "TOP")
        bouton_quitter = tk.Button(texte = "Quitter")
        bouton_quitter.pack(side = "TOP", anchor = "E")
        joueur_label = tk.Label(text = "Joueur")