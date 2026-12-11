import os

os.makedirs("test_folder", exist_ok=True)

names = ["report.pdf", "photo.jpg", "picture.png", "movie.mp4",
         "backup.zip", "notes.txt", "game.py"]

for name in names:
    open("test_folder/" + name, "w").close()

print("Test files created!")