import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk 
from DraggableWidget import DraggableWidget

class GameView(tk.Tk):
    def __init__(self, controler):
        super().__init__()
        self.title("Infinite Crafter")
        title = tk.Label(text="Infinite Crafter")
        title.pack(side=tk.TOP)
        self.controler = controler
        self.geometry("1280x720")
        self.create_widgets()
        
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
        
        self.refresh_ui()

        # Quit button

        self.quit_button = tk.Button(self, text="Quitter", command=self.quit)
        self.quit_button.place(x=0, y=0)
        self.quit_button.bind("<Button-1>", self.controler.return_to_menu)

        # Hint button
        self.hint_button = tk.Button(self, text="💡 Obtenir un indice", command=self.controler.display_hint)
        self.hint_button.place(x=self.quit_button.winfo_reqwidth() + 10, y=0)

        # Bin icon
        try:
            # Use PIL to load JPG and convert to PhotoImage
            bin_pil_image = Image.open("assets/pictures/Poubelle.jpg")
            bin_pil_image = bin_pil_image.resize((64, 64), Image.Resampling.LANCZOS)  # Resize if needed
            bin_image = ImageTk.PhotoImage(bin_pil_image)
            self.bin_icon = tk.Label(self, image=bin_image)
            self.bin_icon.image = bin_image  
            self.bin_icon.place(x=0, rely=1.0, anchor="sw")
        except Exception as e:
            print(f"Could not load bin icon: {e}")
            # Fallback to text
            self.bin_icon = tk.Label(self, text="🗑️", font=("Arial", 32))
            self.bin_icon.place(x=0, rely=1.0, anchor="sw")

        self.bin_icon.bin = True  # Custom attribute to identify the bin

        self.bin_icon.bind("<Button-1>", self.controler.clear_all_draggable_items)


    def on_frame_configure(self, event):
        """Mise à jour de la région de défilement quand le contenu change"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    

    def on_canvas_configure(self, event):
        """Redimensionnement de la fenêtre du scroll_frame quand le canvas change"""
        self.canvas.itemconfig(self.scroll_window, width=event.width)
    

    def refresh_ui(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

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
        # Frame
            item_entry_frame = tk.Frame(self.scroll_frame, bg="white")
            item_entry_frame.pack(pady=10, padx=30, anchor="w", fill=tk.X)
            if useless:
                item_entry_frame.config(bg="lightgrey")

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

            # Bind click event to create draggable image
            item_entry_frame.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event))
            name_label.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event))
            image_widget.bind("<Button-1>", lambda event: self.create_draggable_widget(item, event))



    def create_draggable_widget(self, item, event):
        """Create a draggable image widget when clicking on an item frame"""
        try:
            if item.tk_image is None:
                images_folder_path = "assets/pictures/"
                image = Image.open(images_folder_path + item.image_name)
                image = image.resize((64, 64), Image.Resampling.LANCZOS) 
                photo_img = ImageTk.PhotoImage(image)
                item.tk_image = photo_img
            
            label = tk.Label(self, image=item.tk_image, bg="white", relief="raised", borderwidth=2)
            
            x = event.widget.winfo_rootx() - self.winfo_rootx() + event.x
            y = event.widget.winfo_rooty() - self.winfo_rooty() + event.y
            
            label.place(x=x, y=y)
            draggable_widget = DraggableWidget(label, item, self.controler.merge_items)
            
        except Exception as e:
            print(f"Error creating draggable item for {item.name}: {e}")
            # Create a text-based draggable widget as fallback
            label = tk.Label(self, text=item.name, bg="lightgray", relief="raised", borderwidth=2)
            
            x = event.widget.winfo_rootx() - self.winfo_rootx() + event.x
            y = event.widget.winfo_rooty() - self.winfo_rooty() + event.y
            
            label.place(x=x, y=y)
            draggable_widget = DraggableWidget(label, item, self.controler.merge_items)

    
    def display_hint_popup(self, message):
        messagebox.showinfo("Indice", message)

    def quit(self):
        self.destroy()


