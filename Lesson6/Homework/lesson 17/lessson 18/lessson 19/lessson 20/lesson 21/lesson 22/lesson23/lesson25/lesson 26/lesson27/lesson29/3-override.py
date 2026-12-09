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
            
            
    def increment_odometer(self, kilometers):
        self.odometer_reading += kilometers
        
class Battry:
    def __init__(self,battery_size = 40):
        self.battery_size = battery_size
        
    def describeBattery(self):
        print(f"this car has a {self.battery_size}-km battery")
        
    def get_range(self):
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225
        print(f"this car can go about{range} kilometers on full charge")
        
class ElectricCar(car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battry()
        
        
        
myleaf = ElectricCar("nissan", "leaf", 2024)
print(myleaf.getdescriptivename())
myleaf. battery.describeBattery()
myleaf.battery.get_range()