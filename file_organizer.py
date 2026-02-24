import os
import shutil

import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()

folder_path = filedialog.askdirectory(title="Select Folder to Organize")

if folder_path:
    print("Selected folder:", folder_path)
else:
    print("No folder selected!")

files = os.listdir(folder_path)

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3"]
}

for file in files:
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()

        for folder_name, extensions in file_types.items():
            if extension in extensions:

                destination_folder = os.path.join(folder_path, folder_name)

                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder)

                shutil.move(file_path, os.path.join(destination_folder, file))
                print(f"Moved {file} to {folder_name}")
                break 

print("Files Organized Successfully ✅")