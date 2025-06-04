import tkinter as tk
from tkinter import ttk, messagebox, font
from PIL import Image, ImageTk 
from DraggableWidget import DraggableWidget

class GameView(tk.Tk):
    """
        La vue du jeu.

        Propriétés:
            controler (GameControler): Le contrôleur du jeu.
            et tous les widgets tkinter nécessaires pour l'interface graphique.
    """
    def __init__(self, controler):
        
        super().__init__()
        self.title("Infinite Crafter")
        self.controler = controler
        self.geometry("1600x900")
        self.widgets_font = font.Font(family = "Cascadia Code", size = 20)
        self.create_widgets()
        
    def create_widgets(self):
        """Crée et configure les widgets de l'interface graphique du jeu."""

        # Right area
        self.right_frame = tk.Frame(self, width=200, bg='#d6fcff')
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y, expand=False)
        self.right_frame.pack_propagate(False)  # Prevent frame from shrinking to fit content
        
        self.canvas = tk.Canvas(self.right_frame, bg='#d6fcff')
        self.scrollbar = ttk.Scrollbar(self.right_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scroll_frame = tk.Frame(self.canvas, bg='#d6fcff')
        self.scroll_window = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.scrollbar.grid(row=0, column=1, sticky="ns")
        self.right_frame.grid_rowconfigure(0, weight=1)
        self.right_frame.grid_columnconfigure(0, weight=1)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.scroll_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind("<Configure>", self.on_canvas_configure)

        self.canvas.bind_all("<MouseWheel>", lambda event: self.canvas.yview_scroll(int(-1*(event.delta/120)), "units"))

        # Quit button
        self.quit_button = tk.Button(self, text="Quitter", command=self.quit, font = self.widgets_font, bg = "#ff7171")
        self.quit_button.place(x=0, y=0)
        self.quit_button.bind("<Button-1>", self.controler.return_to_menu)

        # Hint button
        self.hint_button = tk.Button(self, text="💡 Obtenir un indice", command=self.controler.display_hint, font = self.widgets_font, bg = "#f5eb95")
        self.hint_button.place(x=self.quit_button.winfo_reqwidth() + 10, y=0)

        # Score Label
        self.score_label = tk.Label(self, text="Score: 0/0", font=self.widgets_font)
        self.score_label.place(x=self.quit_button.winfo_reqwidth() + self.hint_button.winfo_reqwidth() + 20, y=0)

        # Bin icon
        try:
            bin_pil_image = Image.open("assets/pictures/Poubelle.jpg")
            bin_pil_image = bin_pil_image.resize((64, 64), Image.Resampling.LANCZOS)  
            bin_image = ImageTk.PhotoImage(bin_pil_image)
            self.bin_icon = tk.Label(self, image=bin_image)
            self.bin_icon.image = bin_image  
            self.bin_icon.place(x=0, rely=1.0, anchor="sw")
        except Exception as e:
            print(f"Could not load bin icon: {e}")
            self.bin_icon = tk.Label(self, text="🗑️", font=("Arial", 32))
            self.bin_icon.place(x=0, rely=1.0, anchor="sw")

        # On met un booléen custom dans le widget tkinter de la poubelle pour l'identifier facilement (pour le drag n drop).
        self.bin_icon.bin = True 
        self.bin_icon.bind("<Button-1>", self.controler.clear_all_draggable_items)

        # Update the whole UI
        self.refresh_ui()



    def on_frame_configure(self, event):
        """Met à jour la région de défilement lorsque le contenu du cadre change"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    

    def on_canvas_configure(self, event):
        """Redimensionne la fenêtre du scroll_frame lorsque la taille du canevas change"""
        self.canvas.itemconfig(self.scroll_window, width=event.width)
    

    def refresh_ui(self):
        """Rafraîchit l'interface utilisateur, met à jour le score et la liste des items découverts."""

        # Update score label
        score, total = self.controler.get_score()
        self.score_label.config(text=f"Score : {score}/{total}")

        # Clear previous items
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        # Re-populate items
        useless_items = self.controler.find_useless_items()
        items = list(self.controler.game_model.discovered_items)

        for item in items:
            useless = False
            for uselsess_item in useless_items:
                if item.name == uselsess_item.name:
                    useless = True
                    break

            self.create_item_frame(item, useless)

    def create_item_frame(self, item, useless):
        """
        Crée un cadre pour un item dans la liste des items découverts.

        Args:
            item (Item): L'item à afficher.
            useless (bool): True si l'item est inutile, False sinon.
        """
        # Frame
        item_entry_frame = tk.Frame(self.scroll_frame, bg="white")
        item_entry_frame.pack(pady=10, padx=30, anchor="w", fill=tk.X)

        # Image
        try:
            if item.tk_image is None:
                images_folder_path = "assets/pictures/"
                image = Image.open(images_folder_path + item.image_name)
                image = image.resize((64, 64), Image.Resampling.LANCZOS) 
                photo_img = ImageTk.PhotoImage(image)
                item.tk_image = photo_img

            image_widget = tk.Label(item_entry_frame, image=item.tk_image)
            image_widget.pack(side=tk.LEFT, padx=10)

        except:
            image_widget = tk.Label(item_entry_frame, text="[ ]", relief="solid", borderwidth=1, width=3, height=1)
            image_widget.pack(side=tk.LEFT, padx=(10, 10), ipadx=22, ipady=22)
            print(f"Image non trouvée pour {item.name}: {images_folder_path + item.image_name}")

        # Name
        name_label = tk.Label(item_entry_frame, text=item.name, font=("Arial", 14), bg="white")
        name_label.pack(side=tk.LEFT)

        if useless:
            item_entry_frame.config(bg="lightgrey", cursor="arrow")
            name_label.config(bg="lightgrey", cursor="arrow")
            image_widget.config(cursor="arrow") 

            item_entry_frame.config(cursor="X_cursor")
            name_label.config(cursor="X_cursor")
            image_widget.config(cursor="X_cursor") 
        else:
            item_entry_frame.config(cursor="hand2")
            name_label.config(cursor="hand2")
            image_widget.config(cursor="hand2") 
            
            item_entry_frame.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event, start_dragging_immediately=True))
            name_label.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event, start_dragging_immediately=True))
            image_widget.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event, start_dragging_immediately=True))



    def create_draggable_widget(self, item, event, start_dragging_immediately=False):
        """
        Crée un widget déplaçable pour un item.

        Args:
            item (Item): L'item pour lequel créer le widget.
            event (Event): L'événement de clic qui a déclenché la création.
        """
        try:
            if item.tk_image is None:
                images_folder_path = "assets/pictures/"
                image = Image.open(images_folder_path + item.image_name)
                image = image.resize((64, 64), Image.Resampling.LANCZOS) 
                photo_img = ImageTk.PhotoImage(image)
                item.tk_image = photo_img
            
            label = tk.Label(self, image=item.tk_image, bg="white", relief="raised", borderwidth=2)
            
        except Exception as e:
            print(f"Error creating draggable item for {item.name}: {e}")
            label = tk.Label(self, text=item.name, bg="lightgray", relief="raised", borderwidth=2)
            
        x = event.widget.winfo_rootx() - self.winfo_rootx() + event.x
        y = event.widget.winfo_rooty() - self.winfo_rooty() + event.y
        
        label.place(x=x-32, y=y-32)
        draggable_widget = DraggableWidget(label, item, self.controler.merge_items)

        if (start_dragging_immediately):
            draggable_widget.on_start(event)
            label.grab_set()

    def display_hint_popup(self, message):
        """
        Affiche une fenêtre popup avec un message d'indice.

        Args:
            message (str): Le message à afficher.
        """
        messagebox.showinfo("Indice", message)
        
    def display_end_game(self) : 
        """
        Affiche une fenêtre popup "Vous avez gagné"

        Returns
        -------
        None.

        """
        messagebox.showinfo("Fin de la partie", "Bravo, vous avez gagné ! ")

    def quit(self):
        """Ferme la fenêtre du jeu."""
        self.destroy()


