class Dog:
    def __init__(self,name,breed,diet):
        self.name = name
        self.breed = breed
        self.diet = diet

    def bark(self):
        print(self.name, 'barks')

    def sit(self):
        print(self.name, 'sits')

# dog1 = Dog('rico', 'schanuzer', 'apples')
# dog2 = Dog('pepe', 'schnauzer', 'kibble')
# dog3 = Dog('obie', 'aussie', 'meat')
# dog4 = Dog('angel', 'hound', 'bones')

# print(dog1.name, 'likes', dog1.diet)
# dog1.bark()
