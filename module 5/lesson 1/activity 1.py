class Dog:

    #Constructor
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    #Method
    def bark(self):
        print(f"{self.name} says Woof!")

dog1 = Dog("Rex", "Golden Retreiver")
dog2 = Dog("Riboon", "Poodle")
dog3 = Dog("Max", "Baegle")

dog1.bark()
dog2.bark()
dog3.bark()

print(f"The first dog is {dog1.name}. he is a {dog1.breed}")
print(f"The second dog is {dog2.name}. he is a {dog2.breed}")
print(f"The third dog is {dog3.name}. he is a {dog3.breed}")