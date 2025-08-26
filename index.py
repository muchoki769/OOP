# Actitvity 1
class House:
    def __init__(self, flat,mansion):
        self.flat = flat
        self.mansion=mansion
#attributes
house1=House("8Floors", "3floors Compound")  
house2=House("red and beige", "10Acres Compound")

class Mainsonatte(House):
    pass
house3 = Mainsonatte("Runda", "5Acres Compound")

print(house1.flat)
print(house2.mansion)
print(house3.mansion)

#Activity 2
class car:
    def move(self):
        return "Driving"
    
class plane:
    def move(self):
        return"Flying" 
for vehicle in [car(), plane()]:
    print(vehicle.move())       
        
