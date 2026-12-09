
import tkinter as tk
from tkinter import ttk


class PastaShapeGallery:
    def __init__(self, root):
        self.root = root
        self.root.title("Pasta Shape Surface Gallery")
        self.root.geometry("1050x720")
        self.root.minsize(850, 620)
        self.root.configure(bg="#f4efe6")

        self.zoom = tk.IntVar(value=100)
        self.selected_shape = tk.StringVar(value="Penne")

        self.shapes = {
            "Penne": {
                "description": "Short, tube-shaped pasta with diagonally cut ends.",
                "comparison": "Hollow tube with angled openings.",
                "color": "#e7b45b"
            },
            "Fusilli": {
                "description": "Spiral-shaped pasta with twisted ridges.",
                "comparison": "Curved spiral outline with repeated turns.",
                "color": "#d99b42"
            },
            "Farfalle": {
                "description": "Bow-tie pasta with pinched center.",
                "comparison": "Two wide ends joined by a narrow middle.",
                "color": "#efc66c"
            },
            "Spaghetti": {
                "description": "Long, thin, cylindrical strands of pasta.",
                "comparison": "Multiple parallel thin lines.",
                "color": "#e6bd69"
            },
            "Macaroni": {
                "description": "Small curved tubes with hollow openings.",
                "comparison": "Curved tube with visible hollow ends.",
                "color": "#dba64e"
            },
            "Shell": {
                "description": "Curved shell-shaped pasta with ridged edges.",
                "comparison": "Rounded shell outline with internal ridges.",
                "color": "#e9b85d"
            }
        }

        self.build_interface()
        self.draw_shape()

    def build_interface(self):
        header = tk.Frame(self.root, bg="#303b50", height=65)
        header.pack(fill="x")

        tk.Label(
            header,
            text="PASTA SHAPE SURFACE GALLERY",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#303b50"
        ).pack(pady=17)

        main = tk.Frame(self.root, bg="#f4efe6", padx=18, pady=15)
        main.pack(fill="both", expand=True)

        selection = ttk.LabelFrame(
            main, text="Select a Pasta Shape", padding=12
        )
        selection.pack(fill="x", pady=(0, 12))

        self.shape_buttons = {}

        for name in self.shapes:
            button = tk.Button(
                selection,
                text=name,
                width=12,
                font=("Arial", 10, "bold"),
                bg="#e7d4b3",
                activebackground="#d6b783",
                command=lambda shape=name: self.select_shape(shape)
            )
            button.pack(side="left", padx=5, pady=5)
            self.shape_buttons[name] = button

        zoom_frame = ttk.LabelFrame(
            main, text="Zoom Control", padding=10
        )
        zoom_frame.pack(fill="x", pady=(0, 12))

        self.zoom_label = ttk.Label(
            zoom_frame, text="Zoom: 100%"
        )
        self.zoom_label.pack()

        ttk.Scale(
            zoom_frame,
            from_=50,
            to=160,
            variable=self.zoom,
            command=self.update_zoom
        ).pack(fill="x", padx=10, pady=8)

        content = tk.Frame(main, bg="#f4efe6")
        content.pack(fill="both", expand=True)

        drawing_frame = ttk.LabelFrame(
            content, text="Pasta Outline Canvas", padding=10
        )
        drawing_frame.pack(
            side="left", fill="both", expand=True, padx=(0, 10)
        )

        self.canvas = tk.Canvas(
            drawing_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#c9c2b6"
        )
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.draw_shape())

        info_frame = ttk.LabelFrame(
            content, text="Shape Information", padding=18
        )
        info_frame.pack(side="right", fill="both", expand=True)

        self.name_label = tk.Label(
            info_frame,
            text="Penne",
            font=("Arial", 21, "bold"),
            fg="#303b50",
            bg="#f4efe6"
        )
        self.name_label.pack(pady=15)

        self.description_label = tk.Label(
            info_frame,
            text="",
            font=("Arial", 12),
            wraplength=280,
            justify="center",
            bg="#f4efe6"
        )
        self.description_label.pack(pady=15)

        ttk.Separator(info_frame).pack(fill="x", pady=12)

        tk.Label(
            info_frame,
            text="Outline Comparison",
            font=("Arial", 12, "bold"),
            bg="#f4efe6"
        ).pack(pady=8)

        self.comparison_label = tk.Label(
            info_frame,
            text="",
            font=("Arial", 11),
            wraplength=280,
            justify="center",
            bg="#f4efe6"
        )
        self.comparison_label.pack(pady=8)

        self.zoom_info = tk.Label(
            info_frame,
            text="Current zoom: 100%",
            font=("Arial", 10),
            fg="#555555",
            bg="#f4efe6"
        )
        self.zoom_info.pack(pady=15)

        tk.Button(
            info_frame,
            text="Reset Zoom",
            command=self.reset_zoom,
            bg="#303b50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7
        ).pack(pady=10)

        footer = tk.Label(
            main,
            text="Explore different pasta outlines using the shape buttons and zoom control.",
            font=("Arial", 10),
            bg="#f4efe6",
            fg="#555555"
        )
        footer.pack(pady=8)

    def select_shape(self, shape):
        self.selected_shape.set(shape)

        for name, button in self.shape_buttons.items():
            button.configure(
                bg="#d6b783" if name == shape else "#e7d4b3"
            )

        self.draw_shape()

    def update_zoom(self, value):
        zoom_value = int(float(value))
        self.zoom_label.config(text=f"Zoom: {zoom_value}%")
        self.zoom_info.config(text=f"Current zoom: {zoom_value}%")
        self.draw_shape()

    def reset_zoom(self):
        self.zoom.set(100)
        self.update_zoom(100)

    def draw_shape(self):
        if not hasattr(self, "canvas"):
            return

        self.canvas.delete("all")

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        if width < 100 or height < 100:
            return

        shape = self.selected_shape.get()
        details = self.shapes[shape]
        color = details["color"]

        self.name_label.config(text=shape)
        self.description_label.config(text=details["description"])
        self.comparison_label.config(text=details["comparison"])

        scale = self.zoom.get() / 100
        cx = width / 2
        cy = height / 2

        self.canvas.create_text(
            cx, 30,
            text=f"{shape} - Outline View",
            font=("Arial", 14, "bold"),
            fill="#303b50"
        )

        if shape == "Penne":
            self.draw_penne(cx, cy, scale, color)
        elif shape == "Fusilli":
            self.draw_fusilli(cx, cy, scale, color)
        elif shape == "Farfalle":
            self.draw_farfalle(cx, cy, scale, color)
        elif shape == "Spaghetti":
            self.draw_spaghetti(cx, cy, scale, color)
        elif shape == "Macaroni":
            self.draw_macaroni(cx, cy, scale, color)
        elif shape == "Shell":
            self.draw_shell(cx, cy, scale, color)

        self.canvas.create_text(
            cx, height - 30,
            text=f"Zoom level: {self.zoom.get()}%",
            font=("Arial", 10),
            fill="#555555"
        )

    def draw_penne(self, x, y, s, color):
        w, h = 210 * s, 85 * s
        points = [
            x-w/2, y-h/2+20*s,
            x+w/2, y-h/2,
            x+w/2, y+h/2-20*s,
            x-w/2, y+h/2
        ]
        self.canvas.create_polygon(
            points, fill=color, outline="#76501e", width=3
        )
        self.canvas.create_oval(
            x-w/2-7*s, y-h/2+10*s,
            x-w/2+20*s, y+h/2+10*s,
            fill="#fff0c9", outline="#76501e", width=2
        )

    def draw_fusilli(self, x, y, s, color):
        for i in range(3):
            offset = (i - 1) * 48 * s
            self.canvas.create_arc(
                x-85*s+offset, y-75*s,
                x+85*s+offset, y+75*s,
                start=30, extent=300,
                style="arc", outline=color, width=16*s
            )
        self.canvas.create_text(
            x, y+110*s, text="Spiral ridges",
            fill="#76501e", font=("Arial", 10)
        )

    def draw_farfalle(self, x, y, s, color):
        self.canvas.create_polygon(
            x-120*s, y-65*s,
            x-15*s, y-15*s,
            x+15*s, y-15*s,
            x+120*s, y-65*s,
            x+100*s, y+65*s,
            x+15*s, y+15*s,
            x-15*s, y+15*s,
            x-100*s, y+65*s,
            fill=color, outline="#76501e", width=3
        )
        self.canvas.create_line(
            x, y-15*s, x, y+15*s,
            fill="#76501e", width=4
        )

    def draw_spaghetti(self, x, y, s, color):
        for i in range(7):
            offset = (i-3) * 14 * s
            self.canvas.create_line(
                x-140*s, y+offset,
                x+140*s, y+offset,
                fill=color, width=max(2, int(5*s)),
                capstyle=tk.ROUND
            )

    def draw_macaroni(self, x, y, s, color):
        self.canvas.create_arc(
            x-110*s, y-95*s,
            x+110*s, y+95*s,
            start=200, extent=140,
            style="arc", outline=color, width=35*s
        )
        self.canvas.create_arc(
            x-110*s, y-95*s,
            x+110*s, y+95*s,
            start=200, extent=140,
            style="arc", outline="#76501e", width=2
        )

    def draw_shell(self, x, y, s, color):
        self.canvas.create_arc(
            x-110*s, y-100*s,
            x+110*s, y+100*s,
            start=0, extent=180,
            style="pieslice", fill=color,
            outline="#76501e", width=3
        )
        for offset in [-60, -30, 0, 30, 60]:
            self.canvas.create_line(
                x, y,
                x+offset*s, y-80*s,
                fill="#a87530", width=2
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = PastaShapeGallery(root)
    root.mainloop()
