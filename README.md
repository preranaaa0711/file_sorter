# Command Line File Organizer (Python Utility Project)

##  Project Goal
This project is a Command Line Interface (CLI) utility designed to automatically sort and organize files in a target directory (like a Downloads folder) into dedicated subfolders based on their file extension. In this case, this code has been used to sort out the downloads folders of my personal computer  into respective subfolders for better management.

##  Key Features and why I chose to do this?
* **Automated Sorting:** Files are moved into categories like 'Documents', 'Images', 'Videos', etc.
* **Robust File Handling:** Utilizes `os` and `shutil` for reliable cross-platform file manipulation.
* **Progress Tracking:** Uses the `tqdm` library to provide a real-time progress bar for a professional user experience.


## 🛠️ Technology Stack
* **Language:** Python 3
* **Core Libraries:** `os`, `shutil`
* **Utility:** `tqdm` (for progress visualization)

##  How to Run Locally

1.  **Clone the Repository:**
    ```bashgit config user.name
git config user.email
    git clone [https://github.com/preranaaa0711/file_sorter.git]
    cd file_sorter
    ```
2.  **Setup Environment:**
    ```bash
    python -m venv venv
    # Activate environment (Windows)
    .\venv\Scripts\activate
    # Activate environment (Mac/Linux)
    # source venv/bin/activate

    # Install dependencies
    pip install -r requirements.txt
    ```
3.  **Configure Target Directory:**
    * Open `sorter.py` and set the `TARGET_DIR` variable to the path of the folder you want to clean (e.g., your Downloads folder). Do note any file path can be used and can be sorted depending on your file location.
4.  **Execute the Script:**
    ```bash
    python sorter.py
    ```
---
*Screenshot of the sorted downloads folder in my personal computer*
![alt text](image-1.png)