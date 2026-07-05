# Defining a blueprint
class Dog:
    # The Constructor: sets up initial data for every new dog
    def __init__(self, name, breed):
        self.name = name    # Attribute (Instance variable)
        self.breed = breed  # Attribute (Instance variable)

    # Method: An action the object can perform
    def bark(self):
        return f"{self.name} says Woof!"

# Creating instances (Objects)
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "German Shepherd")

print(dog1.bark())  # Output: Buddy says Woof!
