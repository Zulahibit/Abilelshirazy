import tkinter as tk
from tkinter import filedialog, messagebox

class Notepad:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Notepad")
        self.file_path = None

        # Text area
        self.text_area = tk.Text(root, undo=True)
        self.text_area.pack(fill="both", expand=True)

        # Menu
        menu_bar = tk.Menu(root)
        root.config(menu=menu_bar)

        # FILE MENU
        file_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=root.quit)

        # EDIT MENU
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Cut", command=lambda: root.focus_get().event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: root.focus_get().event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: root.focus_get().event_generate("<<Paste>>"))
        edit_menu.add_command(label="Select All", command=lambda: self.text_area.tag_add("sel", "1.0", "end"))
        edit_menu.add_command(label="Undo", command=self.text_area.edit_undo)
        edit_menu.add_command(label="Redo", command=self.text_area.edit_redo)

        # HELP MENU
        help_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.about)

    # ========================
    # FILE FUNCTIONS
    # ========================

    def new_file(self):
        self.file_path = None
        self.text_area.delete(1.0, "end")

    def open_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not path:
            return

        self.file_path = path
        with open(path, "r") as file:
            content = file.read()
            self.text_area.delete(1.0, "end")
            self.text_area.insert(1.0, content)

    def save_file(self):
        if not self.file_path:
            path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            if not path:
                return
            self.file_path = path

        with open(self.file_path, "w") as file:
            content = self.text_area.get(1.0, "end-1c")
            file.write(content)

    # ========================
    # ABOUT
    # ========================
    def about(self):
        messagebox.showinfo("About Notepad", "Notepad Python by (Nama Kamu)")

# Jalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    Notepad(root)
    root.mainloop()
