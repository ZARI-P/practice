class car:
    def __init__(self, make, model, year):
        self.make = make
        self.model= model
        self.year = year
        self.odometer_reading = 0
        
    def getdescriptivename(self):
        longname = f"{self.year} {self.make} {self.model}"
        return longname
    
    def read_odometer(self):
        print(f"this car has {self.odometer_reading} kilometers on it")
        
    def updateodometer(self, mileage):
        # 1 mileage = 1 km
        if mileage >= self.odometer_reading:
         self.odometer_reading = mileage
        else:
            print("you cant roll back an odometer!! ")
        
mynewcar = car("G class", "Mansory", "2026")
print(mynewcar.getdescriptivename())
mynewcar.updateodometer(-5)
mynewcar.read_odometer()