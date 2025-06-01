# Class inspirée de https://infoforall.fr/python/python-act280.html 

class DraggableWidget():
    def __init__(self, widget, item, merge_callback):
        self.widget = widget
        self.start_x = 0
        self.start_y = 0
        self.widget.item = item
        self.merge_callback = merge_callback

        """Bind drag events to a widget and all its children recursively"""
        widget.bind("<ButtonPress-1>", self.on_start)
        widget.bind("<B1-Motion>", self.on_drag)
        widget.bind("<ButtonRelease-1>", self.on_drop)
        widget.configure(cursor="hand2")
        for child in widget.winfo_children():
            self.bind_events_to_widget_and_children(child)

        widget.is_draggable = True
        widget.item = item 
        
    def on_start(self, event):
        self.start_x = event.x
        self.start_y = event.y
        try:
            self.widget.lift()        
        except:
            pass

    def on_drag(self, event):
        x = self.widget.winfo_x() + (event.x - self.start_x)
        y = self.widget.winfo_y() + (event.y - self.start_y)
        
        self.widget.place(x=x, y=y)

    def on_drop(self, event):
        self.widget.grab_release()

        self.widget.place_forget()
        
        x, y = event.widget.winfo_pointerxy()
        target = event.widget.winfo_containing(x, y)
        
        current_x = self.widget.winfo_x()
        current_y = self.widget.winfo_y()
        self.widget.place(x=current_x, y=current_y)
        
        # Check if target exists and has an item attribute, and it's not the dragged widget itself
        if target is not None and hasattr(target, 'item') and target.item is not None and target != self.widget:
            item1 = self.widget.item
            item2 = target.item
            self.merge_callback(item1, item2, event)

            if item1.merge_dict.get(item2, None) is not None:
                # Destroy the items after they marged
                self.widget.destroy()
                target.destroy()

        if target is not None and hasattr(target, 'bin') and target.bin:
            # If the target is a bin, destroy the widget
            self.widget.destroy()
