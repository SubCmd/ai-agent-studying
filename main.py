from pathlib import Path

path = Path("note.txt")
with path.open("w", encoding="utf-8") as file:
    file.write("note\n")
with path.open("r", encoding="utf-8") as file:
    text = file.read()
print(text.strip())