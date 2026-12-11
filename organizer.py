import os
import shutil
import logging
# Write all messages into a log file, with the time
logging.basicConfig(
    filename="organizer_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
# Which extension goes into which folder
categories = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".zip": "Archives",
    ".rar": "Archives",
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
}

source = "test_folder"
moved = 0
failed = 0

for item in os.scandir(source):
    if item.is_file():
        name, extension = os.path.splitext(item.name)
        extension = extension.lower()

        folder = categories.get(extension, "Others")

        destination = os.path.join(source, folder)
        os.makedirs(destination, exist_ok=True)

        # Avoid overwriting: add _1, _2... if the name exists
        target = os.path.join(destination, item.name)
        counter = 1
        while os.path.exists(target):
            target = os.path.join(destination, name + "_" + str(counter) + extension)
            counter = counter + 1

        try:
            shutil.move(item.path, target)
            print("Moved:", item.name, "->", folder)
            logging.info("Moved %s -> %s", item.name, folder)
            moved = moved + 1
        except PermissionError:
            print("No permission to move:", item.name)
            logging.error("No permission to move %s", item.name)
            failed = failed + 1
        except Exception as error:
            print("Could not move", item.name, "-", error)
            logging.error("Could not move %s - %s", item.name, error)
            failed = failed + 1
logging.info("Done. Moved: %d, Failed: %d", moved, failed)
print()
print("=" * 30)
print("   ORGANIZER SUMMARY")
print("=" * 30)
print("Files moved :", moved)
print("Files failed:", failed)
print("=" * 30)