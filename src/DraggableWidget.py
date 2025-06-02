# Class inspirée de https://infoforall.fr/python/python-act280.html 
# Aide de Copilot pour la gestion des événements Tkinter

class DraggableWidget():
    """
    Rend un widget Tkinter déplaçable à la souris (drag and drop). Elle est utile pour les items dans le jeu.
    Elle gère les événements de la souris pour initier le déplacement, suivre le mouvement et finaliser le déplacement. 
    Elle permet également de gérer la fusion d'objets si un widget est déposé sur un autre widget du genre.
    """
    def __init__(self, widget, item, merge_callback):
        """
        Initialise un nouveau widget déplaçable.

        Args:
            widget (Widget): Le widget Tkinter à rendre déplaçable.
            item (Item): L'objet associé à ce widget, utilisé lors des fusions.
            merge_callback (function):  Une fonction à appeler lorsqu'un DraggableWidget est déposé sur un autre pour tenter une fusion.
                                        Cette fonction doit accepter trois arguments : l'item du widget déplacé (Item), l'item du widget cible (Item), 
                                        et l'événement de dépôt (event).
        """
        self.widget = widget
        self.start_x = 0
        self.start_y = 0
        self.widget.item = item
        self.merge_callback = merge_callback

        widget.bind("<ButtonPress-1>", self.on_start)
        widget.bind("<B1-Motion>", self.on_drag)
        widget.bind("<ButtonRelease-1>", self.on_drop)
        widget.configure(cursor="hand2")
        for child in widget.winfo_children():
            self.bind_events_to_widget_and_children(child)

        # On stocke dans le widget tkinter l'item associé pour pouvoir le retrouver facilement ainsi qu'un booléan pour savoir si le widget est un DraggableWidget.
        widget.is_draggable = True
        widget.item = item 
        
    def on_start(self, event):
        """
        Gère l'événement de clic initial pour commencer le déplacement.

        Mémorise la position initiale de la souris et élève le widget
        au-dessus des autres pour une meilleure visibilité pendant le glissement.

        Args:
            event: L'objet événement Tkinter (ButtonPress-1).
        """
        self.start_x = event.x
        self.start_y = event.y
        try:
            self.widget.lift()        
        except:
            pass

    def on_drag(self, event):
        """
        Gère l'événement de mouvement de la souris pendant le déplacement.

        Met à jour la position du widget en fonction du mouvement de la souris (fonctionalité de drag).

        Args:
            event: L'objet événement Tkinter (B1-Motion).
        """
        x = self.widget.winfo_x() + (event.x - self.start_x)
        y = self.widget.winfo_y() + (event.y - self.start_y)
        
        self.widget.place(x=x, y=y)

    def on_drop(self, event):
        """
        Gère l'événement de relâchement du bouton de la souris pour terminer le déplacement.

        Finalise la position du widget. Si le widget est déposé sur un autre widget
        compatible (ou une "poubelle"), il tente une fusion via le merge_callback (ou une suppression) 

        Args:
            event: L'objet événement Tkinter (ButtonRelease-1).
        """
        self.widget.grab_release()
        self.widget.place_forget()
        
        x, y = event.widget.winfo_pointerxy()
        target = event.widget.winfo_containing(x, y)
        
        current_x = self.widget.winfo_x()
        current_y = self.widget.winfo_y()
        self.widget.place(x=current_x, y=current_y)
        
        if target is not None and hasattr(target, 'item') and target.item is not None and target != self.widget:
            item1 = self.widget.item
            item2 = target.item
            self.merge_callback(item1, item2, event)

            if item1.merge_dict.get(item2, None) is not None:
                self.widget.destroy()
                target.destroy()

        if target is not None and hasattr(target, 'bin') and target.bin:
            self.widget.destroy()
