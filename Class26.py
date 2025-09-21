"""class student:
    grade=10
    print("Hi i am a student of grade", grade)
ob=student()"""

"""class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
modeIX=Vehicle(240,18)
print("Model Max Speed:" ,modeIX.max_speed)
print("Model Mileage:", modeIX.mileage)
BMW=Vehicle(260,10)
print("BMW Max Speed:" ,BMW.max_speed)
print("BMW Mileage:", BMW.mileage)
GTR=Vehicle(280,16)
print("GTR Max Speed:" ,GTR.max_speed)
print("GTR Mileage:",GTR.mileage)"""

"""class Parrot:
    species="bird"
    def __init__(self,name,age):
        self.name =name
        self.age =age
blu=Parrot("Blu",10)
woo=Parrot("woo",15)
print("Blue is a {}".format(blu.species))
print("Woo is also a {}".format(woo.species))
print("Blu is a {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(woo.name,woo.age))"""

#Homework

class Dog:
    # Class variable shared by all instances
    species = "Canis familiaris"

    def __init__(self, name, breed):
        # Instance variables unique to each instance
        self.name = name
        self.breed = breed

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Breed: {self.breed}")
        print(f"Species: {Dog.species}")
        print("-" * 30)

# Creating two Dog objects of different breeds
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Luna", "German Shepherd")

# Displaying their details
dog1.display_details()
dog2.display_details()




