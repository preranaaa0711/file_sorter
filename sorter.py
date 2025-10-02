# sorter.py

# Dictionary mapping file extensions to folder names
FILE_CATEGORIES = {
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.tiff'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.wmv'],
    'Audio': ['.mp3', '.wav', '.ogg', '.flac'],
    'Archives': ['.zip', '.rar', '.7z', '.tar'],
    'Code': ['.py', '.js', '.html', '.css', '.json', '.yaml'],
}

# The folder to be cleaned (use the full path to your actual Downloads)
TARGET_DIR = "C:\\Users\\Prerana CS\\Downloads"
import os
import shutil
from tqdm import tqdm # Import progress bar

def organize_files(directory):
    print(f"--- Starting organization in: {directory} ---")
    
    # 1. Prepare a reverse lookup: extension -> folder name
    ext_to_folder = {}
    for folder, extensions in FILE_CATEGORIES.items():
        for ext in extensions:
            ext_to_folder[ext] = folder
            
    # 2. Get all items in the target directory
    all_files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    
    # Use tqdm to show a professional progress bar during sorting
    for filename in tqdm(all_files, desc="Sorting Files"):
        try:
            # Get the file extension (e.g., '.pdf')
            name, extension = os.path.splitext(filename)
            extension = extension.lower() # Ensure case-insensitivity
            
            # Find the destination folder
            destination_folder_name = ext_to_folder.get(extension, 'Other')
            
            # Create the full path for the destination folder
            destination_path = os.path.join(directory, destination_folder_name)
            
            # Create the destination folder if it doesn't exist
            if not os.path.exists(destination_path):
                os.makedirs(destination_path)
            
            # Move the file!
            source = os.path.join(directory, filename)
            destination = os.path.join(destination_path, filename)
            shutil.move(source, destination)
            
        except Exception as e:
            print(f"\n[ERROR] Could not process {filename}: {e}")

if __name__ == "__main__":
    if os.path.exists(TARGET_DIR):
        organize_files(TARGET_DIR)
        print("--- Organization Complete! ---")
    else:
        print(f"[ERROR] Target directory not found: {TARGET_DIR}")