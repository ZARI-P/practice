from pathlib import Path

contents = "I love javascript/typescript and golang programming language. \n"
contents += "I code in nestjs and jin framwork. \n"
contents += "They are backend farmwork.\n"

path =  Path("programming.txt")
path.write_text(contents)