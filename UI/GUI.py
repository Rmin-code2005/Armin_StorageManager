import tkinter as tk
from tkinter import ttk, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MainUI:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Storage Manager")
        self.root.geometry("1100x650")
        self.root.minsize(900, 600)

        self.canvas = None
        self._build_layout()

    def _build_layout(self):

        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        # LEFT PANEL
        left_frame = ttk.Frame(self.root, padding=20)
        left_frame.grid(row=0, column=0, sticky="nsew")
        left_frame.columnconfigure(0, weight=1)

        self.status_label = ttk.Label(
            left_frame,
            text="Waiting...",
            background="#d9d9d9",
            anchor="center",
            font=("Segoe UI", 12)
        )
        self.status_label.pack(fill="x", pady=(0, 20))

        # PLOT AREA
        self.plot_container = ttk.Frame(left_frame)
        self.plot_container.pack(expand=True, fill="both")

        # RIGHT PANEL
        right_frame = ttk.Frame(self.root, padding=20)
        right_frame.grid(row=0, column=1, sticky="nsew")
        right_frame.columnconfigure(0, weight=1)

        self.music_path = self._add_path_picker(right_frame, "music path")
        self.media_path = self._add_path_picker(right_frame, "videos and photos path")
        self.output_path = self._add_path_picker(right_frame, "output path")

        # PROGRESS
        progress_frame = ttk.Frame(right_frame)
        progress_frame.pack(fill="x", pady=20)

        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill="x", pady=5)

        self.progress_label = ttk.Label(progress_frame, text="", font=("Segoe UI", 10))
        self.progress_label.pack()

        self.hide_progress()

        # BUTTONS
        btn_frame = ttk.Frame(right_frame)
        btn_frame.pack(side="bottom", pady=30)

        self.copy_btn = ttk.Button(btn_frame, text="COPY")
        self.copy_btn.grid(row=0, column=0, padx=40)

        self.cut_btn = ttk.Button(btn_frame, text="CUT")
        self.cut_btn.grid(row=0, column=1, padx=40)

    def _add_path_picker(self, parent, label_text):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=15)

        lbl = ttk.Label(frame, text=label_text, background="#d9d9d9")
        lbl.pack(fill="x", pady=2)

        row = ttk.Frame(frame)
        row.pack(fill="x")

        entry = ttk.Entry(row)
        entry.pack(side="left", fill="x", expand=True, pady=2)

        btn = ttk.Button(row, text="Browse", width=10,
                         command=lambda: self._open_file_dialog(entry))
        btn.pack(side="left", padx=5)

        return entry

    def _open_file_dialog(self, entry):
        path = filedialog.askdirectory()
        if path:
            entry.delete(0, tk.END)
            entry.insert(0, path)

    # API
    def on_copy(self, callback):
        self.copy_btn.config(command=callback)

    def on_cut(self, callback):
        self.cut_btn.config(command=callback)

    def set_status(self, text: str):
        self.status_label.config(text=text)

    def get_paths(self):
        return {
            "music": self.music_path.get().strip() or None,
            "media": self.media_path.get().strip() or None,
            "output": self.output_path.get().strip() or None
        }

    def show_progress(self):
        self.progress_bar.pack(fill="x", pady=5)
        self.progress_label.pack()

    def hide_progress(self):
        self.progress_bar.pack_forget()
        self.progress_label.pack_forget()

    def update_progress(self, percent: float, text=None):
        self.progress_var.set(percent)
        if text:
            self.progress_label.config(text=text)
        self.root.update_idletasks()

    def update_plot(self, figure):
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        self.canvas = FigureCanvasTkAgg(figure, master=self.plot_container)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def run(self):
        self.root.mainloop()
