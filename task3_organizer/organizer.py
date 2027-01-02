import argparse
import shutil
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).with_name("organizer_log.txt")

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".csv", ".xlsx", ".pptx"],
    "Code": [".py", ".java", ".c", ".html", ".css", ".js"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv"],
}


def find_category(path):
    ending = path.suffix.lower()
    for category, endings in CATEGORIES.items():
        if ending in endings:
            return category
    return "Other"


def free_name(target):
    new_name = target
    number = 1
    while new_name.exists():
        new_name = target.with_name(f"{target.stem}_{number}{target.suffix}")
        number += 1
    return new_name


def write_log(source, target):
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"{time}  {source} -> {target}\n")


def move_file(source, target):
    target.parent.mkdir(exist_ok=True)
    shutil.move(source, target)
    write_log(source, target)


def organize(folder, preview):
    moved = skipped = errors = 0
    own_files = [Path(__file__).resolve(), LOG_FILE.resolve()]
    files = [item for item in folder.iterdir() if item.is_file()]

    for source in files:
        if source.resolve() in own_files:
            skipped += 1
            continue
        try:
            target = free_name(folder / find_category(source) / source.name)
            if not preview:
                move_file(source, target)
            print(f"{source.name} -> {target.parent.name}/{target.name}")
            moved += 1
        except OSError as error:
            print(f"Could not move {source.name}: {error}")
            errors += 1

    if preview:
        print("\nPreview only. Nothing was moved.")
    label = "Would move" if preview else "Moved"
    print(f"{label} {moved}   Skipped {skipped}   Errors {errors}")


def main():
    parser = argparse.ArgumentParser(description="Sort files into folders.")
    parser.add_argument("folder", help="folder to organize")
    parser.add_argument("--preview", action="store_true",
                        help="show the moves without making them")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return
    try:
        organize(folder, args.preview)
    except PermissionError:
        print("You do not have permission to open this folder.")


main()