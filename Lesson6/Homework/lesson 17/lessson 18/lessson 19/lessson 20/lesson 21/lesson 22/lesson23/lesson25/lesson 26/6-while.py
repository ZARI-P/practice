def getformmatedname(firstname, lastname):
    fullname = f"{firstname} {lastname}"
    return fullname;

#Infinity loop
while True:
    print("\nplease enter your name? ")
    print("\n(enter 'q' for closing the application)")
    f_name = input("first name: ")
    if f_name == "q":
        break
    l_name = input("lastname: ")
    if l_name == "q":
        break
    
    formmatedname = getformmatedname(f_name, l_name)
    print(f"\nsalamon aleykom {formmatedname}")
