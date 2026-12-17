class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        
    def getdescriptivename(self):
        longname = f"{self.year} {self.make} {self.model}"
        return longname
    
mynewcar = Car("G class", "Mansory", "2026")

print(mynewcar.getdescriptivename())