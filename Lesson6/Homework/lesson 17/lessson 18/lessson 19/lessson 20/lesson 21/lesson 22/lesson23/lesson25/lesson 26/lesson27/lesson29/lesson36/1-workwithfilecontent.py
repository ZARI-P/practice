from pathlib import Path

# r => Route
p = Path(r"C:\Users\Lenovo T460s\Desktop\python\lesson36\pi-digit.txt")
contents = p.read_text()
lines = contents.splitlines()

pi_string = ""

for line in lines:
    pi_string += line
    
    print(pi_string)
    print(len(pi_string))