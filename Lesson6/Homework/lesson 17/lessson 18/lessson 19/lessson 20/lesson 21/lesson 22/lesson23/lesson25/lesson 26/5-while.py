def getformmatedname(firstname, lastname):
    fullname = f"{firstname} {lastname}"
    return fullname;

#Infinity loop
while True:
    print("\nplease enter your name? ")
    f_name = input("first name: ")
    l_name = input("last name: ")
    
    formmatedname = getformmatedname(f_name, l_name)
    print(f"\nsalamon aleykom{formmatedname}")