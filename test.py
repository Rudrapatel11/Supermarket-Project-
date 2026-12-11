import tkinter as tk
from tkinter import filedialog


# 1. Initialize main window
root = tk.Tk()
root.title("Treeview Table")
root.geometry("500x300")

# 2. Define data columns and sample rows
file_types = [("Image files", "*.jpg *.jpeg *.png *.bmp")]
file_path = filedialog.askopenfilename(title="Select Photo", filetypes=file_types)

root.mainloop()