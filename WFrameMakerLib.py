import tkinter as tk

class WFrame(tk.Frame):
    def __init__(self, master, data, x, y, movible):
        super().__init__(
            master,
            width=data[0],
            height=data[1],
            bg=data[2]
        )
        self.pack_propagate(False)

        self.movible = movible
        self.place(x=x, y=y)

        self.bind("<Button-1>", self.SM)
        self.bind("<B1-Motion>", self.M)

    def SM(self, event):
        if (not self.movible):
            return 0
        self.start_x = event.x
        self.start_y = event.y

        self.lift()

    def M(self, event):
        if (not self.movible):
            return 0
        x = self.winfo_x() + event.x - self.start_x
        y = self.winfo_y() + event.y - self.start_y

        self.place(x=x, y=y)

    def make_draggable(self, widget=None):
        target = widget if widget else self

        target.bind("<Button-1>", self.SM)
        target.bind("<B1-Motion>", self.M)
