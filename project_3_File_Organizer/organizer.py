
import os
import shutil
import logging
from pathlib import Path

# STEP 1: Configure logging
LOG_FILE = Path(__file__).with_name("organizer.log")

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# STEP 2: Define file categories
FILE_CATEGORIES = {
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt",
        ".xls", ".xlsx", ".ppt", ".pptx"
    ],
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".webp"
    ],
    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov"
    ],
    "Archives": [
        ".zip", ".rar", ".7z", ".tar"
    ],
    "Code": [
        ".py", ".java", ".cpp", ".c",
        ".html", ".css", ".js"
    ]
}

# STEP 3: Create extension mapping
EXTENSION_MAP = {}

for category, extensions in FILE_CATEGORIES.items():
    for extension in extensions:
        EXTENSION_MAP[extension] = category


# STEP 4: Handle naming collisions
def get_unique_path(destination):

    destination = Path(destination)

    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        counter += 1


# STEP 5: Main organizer function
def organize_files(folder_path):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    moved = 0
    skipped = 0
    failed = 0

    for entry in os.scandir(folder):

        source = Path(entry.path)

        if entry.is_dir():
            continue

        if source.resolve() == Path(__file__).resolve():
            skipped += 1
            continue

        if source.name == "organizer.log":
            skipped += 1
            continue

        try:
            extension = source.suffix.lower()

            category = EXTENSION_MAP.get(
                extension, "Others"
            )

            category_folder = folder / category

            category_folder.mkdir(exist_ok=True)

            destination = get_unique_path(
                category_folder / source.name
            )

            shutil.move(
                str(source),
                str(destination)
            )

            print(f"Moved: {source.name} -> {category}")

            logging.info(
                "Moved %s to %s",
                source.name,
                category
            )

            moved += 1

        except PermissionError:
            print(f"Permission denied: {source.name}")
            logging.exception("Permission error")
            failed += 1

        except FileExistsError:
            print(f"File already exists: {source.name}")
            logging.exception("File collision")
            failed += 1

        except OSError:
            print(f"Unable to move: {source.name}")
            logging.exception("File operation failed")
            failed += 1

    # STEP 6: Display execution summary
    print("\n========== EXECUTION SUMMARY ==========")
    print(f"Total files moved: {moved}")
    print(f"Total files skipped: {skipped}")
    print(f"Total files failed: {failed}")
    print("=======================================")


# STEP 7: Execute program
if __name__ == "__main__":

    downloads_folder = Path.home() / "Downloads"

    print("AUTOMATED FILE ORGANIZER")
    print("------------------------")

    print("Default folder:", downloads_folder)

    folder_path = input(
        "Enter folder path (press Enter for Downloads): "
    ).strip()

    if not folder_path:
        folder_path = downloads_folder

    organize_files(folder_path)
