class Dog:
    """Creating a class to model a dog"""

    def __init__(self,name,age,diet=None):
        """Initialize name and age attributes"""
        self.name = name
        self.age = age
        self.diet = diet

    def sit(self):
        """Simulate a dog sitting in response to a command"""
        print(f"{self.name} is now sitting")

    def roll_over():
        """Simulate a dog rolling over in response to a command"""
        print(f"{self.name} rolled over!")

my_dog = Dog('Rico',6)
your_dog = Dog('Pepe',3)

print(f'My dogs name is {my_dog.name}.')
print(f'My dog is {my_dog.age} years old.')


