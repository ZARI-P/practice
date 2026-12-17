from pathlib import Path

# r => Route
p = Path(r"C:\Users\Lenovo T460s\Desktop\python\lesson34\pi-digit.txt")
contents = p.read_text()
print(contents)