def getformmatedname(firstname, lastname):
    fullname = f"{firstname} {lastname}"
    return fullname.title()

student = getformmatedname("zahra","pakmand")
print(student)