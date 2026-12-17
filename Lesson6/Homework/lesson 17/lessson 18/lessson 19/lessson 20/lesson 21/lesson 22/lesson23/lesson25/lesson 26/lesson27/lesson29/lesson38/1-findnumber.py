from pathlib import Path

# r => Route
p = Path(r"C:\Users\Lenovo T460s\Desktop\python\lesson38\pi-digit.txt")
contents = p.read_text()

lines = contents.splitlines()
pi_string = ""

for line in lines:
    pi_string += line
    
    #find birthday in pi
    #format birthday yymmdd
    
    birthday = input("Enter your birthday, in the format of yymmdd: ")
    
    if birthday in pi_string:
        print("\nyour birthday arppears in the first milion digits of pi")
    else:
        print("\nyour birthday is not exists in the first milion digits of pi")