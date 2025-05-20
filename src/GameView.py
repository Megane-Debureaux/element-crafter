import tkinter as tk
from tkinter import ttk
from GameModel import GameModel
from PIL import Image, ImageTk 

class GameView(tk.Tk):
    def __init__(self, controler):
        super().__init__()
        self.title("Infinite Crafter")
        title = tk.Label(text="Infinite Crafter")
        title.pack(side=tk.TOP)
        self.controler = controler
        self.geometry("1280x720")
        self.create_widgets()
        self.mainloop()
        
    def create_widgets(self):
        self.right_frame = tk.Frame(self, width=200, bg="lightblue")
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y, expand=False)
        self.right_frame.pack_propagate(False)  # Prevent frame from shrinking to fit content
        
        # Right area

        self.canvas = tk.Canvas(self.right_frame, bg="lightblue")
        self.scrollbar = ttk.Scrollbar(self.right_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scroll_frame = tk.Frame(self.canvas, bg="lightblue")
        self.scroll_window = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.scrollbar.grid(row=0, column=1, sticky="ns")
        self.right_frame.grid_rowconfigure(0, weight=1)
        self.right_frame.grid_columnconfigure(0, weight=1)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.scroll_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind("<Configure>", self.on_canvas_configure)

        self.canvas.bind_all("<MouseWheel>", lambda event: self.canvas.yview_scroll(int(-1*(event.delta/120)), "units"))
        
        self.create_items_list()
    
    def on_frame_configure(self, event):
        """Mise à jour de la région de défilement quand le contenu change"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def on_canvas_configure(self, event):
        """Redimensionnement de la fenêtre du scroll_frame quand le canvas change"""
        self.canvas.itemconfig(self.scroll_window, width=event.width)
    
    def create_items_list(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        useless_items = self.controler.find_useless_items()

        items = list(GameModel("saves/test/test_save.csv").discovered_items)

        for item in items:
            useless = False
            for uselsess_item in useless_items:
                if item.name == uselsess_item.name:
                    useless = True
                    break

            self.add_item_to_items_list(item, useless)

    def add_item_to_items_list(self, item, useless) :

        # Frame
        item_entry_frame = tk.Frame(self.scroll_frame, bg="white")
        item_entry_frame.pack(pady=10, padx=30, anchor="w", fill=tk.X)
        if useless:
            print(f"Item {item.name} est inutile")
            item_entry_frame.config(bg="lightgrey")

        # Image
        try:
            if item.tk_image is None:
                images_folder_path = "assets/photos_cartoon/"
                image = Image.open(images_folder_path + item.image_name)
                image = image.resize((64, 64), Image.Resampling.LANCZOS) 
                photo_img = ImageTk.PhotoImage(image)
                item.tk_image = photo_img

            image_widget = tk.Label(item_entry_frame, image=item.tk_image)
            image_widget.pack(side=tk.LEFT, padx=10)

        except:
            placeholder_label = tk.Label(item_entry_frame, text="[ ]", relief="solid", borderwidth=1, width=3, height=1)
            placeholder_label.pack(side=tk.LEFT, padx=(10, 10), ipadx=22, ipady=22)
            print(f"Image non trouvée pour {item.name}: {images_folder_path + item.image_name}")


        # Name
        name_label = tk.Label(item_entry_frame, text=item.name, font=("Arial", 14), bg="white")
        name_label.pack(side=tk.LEFT)


if __name__ == "__main__":
    from GameControler import GameControler
    test = GameControler("saves/test/test_save.csv")