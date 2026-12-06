from pathlib import Path
from collections import Counter
def summarize_files(folder):
    folder = Path(folder)
    if not folder.is_dir():
        print("Invalid folder.")
        return
    extensions = Counter(
        file.suffix.lower() or "no extension"
        for file in folder.iterdir()
        if file.is_file()
    )
    for extension, count in extensions.items():
        print(f"{extension}: {count} files")
if __name__ == "__main__":
    path = input("Enter folder path: ")
    summarize_files(path)
