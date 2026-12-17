from pathlib import Path

# r => Route
p = Path(r"C:\Users\Lenovo T460s\Desktop\python\lesson37\pi-digit.txt")
contents = p.read_text()
lines = contents.splitlines()

pi_string = ""

for line in lines:
    pi_string += line
    
    print(f"{pi_string[:52]}")
    print(len(pi_string))