from pathlib import Path
import shutil
def organize_files(folder):
    folder = Path(folder)
    if not folder.exists():
        print("Folder not found.")
        return
    for file in folder.iterdir():
        if file.is_file():
            extension = file.suffix.lower().replace(".", "") or "other"
            destination = folder / extension
            destination.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination / file.name))
    print("Files organized successfully!")
if __name__ == "__main__":
    path = input("Enter folder path: ")
    organize_files(path)
