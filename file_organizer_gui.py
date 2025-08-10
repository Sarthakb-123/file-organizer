import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# Store last action for undo
last_moves = []

def organize_files(folder_path):
    global last_moves
    last_moves = []  # Reset undo history
    if not os.path.exists(folder_path):
        messagebox.showerror("Error", "Folder not found!")
        return

    # File type mapping
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
        "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
        "Videos": [".mp4", ".avi", ".mov", ".mkv"],
        "Music": [".mp3", ".wav", ".aac", ".flac"],
        "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"]
    }

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()
            moved = False
            for folder, extensions in file_types.items():
                if ext in extensions:
                    dest_folder = os.path.join(folder_path, folder)
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(dest_folder, filename))
                    last_moves.append((os.path.join(dest_folder, filename), file_path))
                    moved = True
                    break
            if not moved:
                other_folder = os.path.join(folder_path, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, filename))
                last_moves.append((os.path.join(other_folder, filename), file_path))

    messagebox.showinfo("Done", "Files organized successfully!")

def choose_folder():
    folder_path = filedialog.askdirectory()
    if folder_path:
        organize_files(folder_path)

def undo_last_action():
    global last_moves
    if not last_moves:
        messagebox.showinfo("Undo", "No actions to undo.")
        return
    for src, dest in last_moves:
        shutil.move(src, dest)
    last_moves = []
    messagebox.showinfo("Undo", "Last organization undone.")

# Tkinter window setup
root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("300x200")

tk.Label(root, text="Smart File Organizer", font=("Arial", 14)).pack(pady=10)
tk.Button(root, text="Choose Folder", command=choose_folder).pack(pady=5)
tk.Button(root, text="Undo Last Organization", command=undo_last_action).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=5)

root.mainloop()
