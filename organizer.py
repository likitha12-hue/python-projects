import os
import shutil
from datetime import datetime

# Folder path to organize
SOURCE_DIR = "test_folder"

# File type mapping
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv"],
    "Archives": [".zip", ".tar", ".gz"]
}

LOG_FILE = "activity.log"


def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")


def get_folder(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"


def organize_files():
    if not os.path.exists(SOURCE_DIR):
        print("Directory not found!")
        return

    for file in os.listdir(SOURCE_DIR):
        file_path = os.path.join(SOURCE_DIR, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)

            folder_name = get_folder(ext)
            target_folder = os.path.join(SOURCE_DIR, folder_name)

            # Create folder if not exists
            os.makedirs(target_folder, exist_ok=True)

            # Move file
            target_path = os.path.join(target_folder, file)
            shutil.move(file_path, target_path)

            log_action(f"Moved {file} -> {folder_name}/")

    print("Files organized successfully!")


if __name__ == "__main__":
    organize_files()
