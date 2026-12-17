class dog:
    #constractor on python
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def sit(self):
        print(f"{self.name} is sitting now!!! ")
        
    def roll_over(self):
        print(f"{self.name} rolled over!!! ")
        
        
mydog = dog("chezi", 2)
print(f"my dogs name is {mydog.name}")

mydog.sit()