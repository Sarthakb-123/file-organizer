import os
import shutil
import sys
from datetime import datetime

# Smart categories mapping
CATEGORIES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xls", ".xlsx", ".pptx", ".csv"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".exe", ".msi", ".bat", ".sh", ".apk"],
    "Others": []
}

LOG_FILE = "organizer_log.txt"

def log_action(src, dest):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{src} -> {dest}\n")

def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print(f"❌ Folder not found: {folder_path}")
        return

    files_moved = 0
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()
            category = None
            for cat, exts in CATEGORIES.items():
                if ext in exts:
                    category = cat
                    break
            if category is None:
                category = "Others"

            category_folder = os.path.join(folder_path, category)
            os.makedirs(category_folder, exist_ok=True)

            dest_path = os.path.join(category_folder, filename)
            shutil.move(file_path, dest_path)
            log_action(file_path, dest_path)
            files_moved += 1

    print(f"✅ Organized {files_moved} files into categories.")
    print(f"📝 Log saved to: {LOG_FILE}")

def undo_last():
    if not os.path.exists(LOG_FILE):
        print("❌ No log file found. Cannot undo.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        moves = [line.strip().split(" -> ") for line in f]

    for src, dest in reversed(moves):
        if os.path.exists(dest):
            shutil.move(dest, src)

    os.remove(LOG_FILE)
    print("↩️ Undo complete. Files restored to original locations.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("📂 Drag and drop a folder onto this script to organize it.")
        print("Usage: python file_organizer.py <folder_path>")
        print("      python file_organizer.py --undo")
        sys.exit()

    if sys.argv[1] == "--undo":
        undo_last()
    else:
        folder = sys.argv[1]
        organize_folder(folder)
