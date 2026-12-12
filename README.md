# Datheon_Python_Internship

## Task 1: Hangman Word Guessing Game (Console)

A terminal-based Hangman game written in Python 3 using only the standard library.

### Features
- Random word selection from a word list (with a built-in backup list)
- ASCII gallows art that updates with each wrong guess
- 6 attempts per game
- Input validation (single letters only)
- No penalty for repeated guesses
- Win/lose screens and a play-again option

### How to Run
```
python hangman.py
```
Keep `words.txt` in the same folder as `hangman.py`.

### Screenshots


![Win](win.png)




![Lose](lose.png)



### What I Learned
Modular functions, string handling, sets, loops and input validation.
## Task 2: File Organizer

A Python script that automatically sorts files in a folder into subfolders based on their file type, and records every move in a log file.

### Features
- Scans a folder and groups files by extension
- Creates subfolders (Images, Documents, Videos, Audio, etc.)
- Moves each file into the matching subfolder
- Writes every action to `organizer_log.txt`
- Uses only the Python standard library

### Files
- `organizer.py` - main script that organizes the files
- `make_test_files.py` - creates sample files for testing the organizer
- `organizer_log.txt` - log of the files that were moved

### How to Run

1. Create sample files (optional):
```
python make_test_files.py
```

2. Run the organizer:
```
python organizer.py
```
### Screenshots


![Before](Before.png).




![After](After.png).
