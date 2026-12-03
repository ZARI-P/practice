def getformmatedname(firstname, middelname, lastname):
    fullname = f"{firstname} {middelname} {lastname}"
    return fullname.title()

jenifer = getformmatedname("jenifer", "lin", "lopez")
bb = getformmatedname("beniamin", "netanyaho")
print(jenifer)
print(bb)

def getformmatedname(firstname, lastname, middelname = ""):
    if middelname:
        fullname = f"{firstname} {middelname} {lastname}"
    else:
        fullname = f"{firstname} {lastname}"
        return fullname.title()
    
    jenifer = getformmatedname("jenifer", "lin", "lopez")
    bb = getformmatedname("beniamin", "netanyaho")
    print(jenifer)
    print(bb)