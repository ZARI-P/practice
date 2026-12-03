def buildperson(firstname, lastname, age = ''):
    person ={
        'firstname': firstname,
        'lastname' : lastname
    }
    if age:
        person["age"] =age
        return person 
    
    name = buildperson("sina","sasani",age=22)
    print(name)