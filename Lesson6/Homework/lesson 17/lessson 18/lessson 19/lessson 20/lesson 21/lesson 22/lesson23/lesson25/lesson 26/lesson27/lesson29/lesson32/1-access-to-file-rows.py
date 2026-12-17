from pathlib import Path

# r => Route
p = Path(r"C:\Users\Lenovo T460s\Desktop\python\lesson35\pi-digit.txt")
contents = p.read_text()
lines = contents.splitlines()
print(lines)

for line in lines:
    print(line)