from pathlib import Path

path =Path("index.js")
try:
    contents = path.read_text(encoding="utf-8")
except FileNotFoundError:
    print(f"sorry, the file {path} does not exists")
else:
    print(contents)