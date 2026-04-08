class Dog:
    """Making a new class about my dogs"""
    def __init__(self,type,color,temparment):
        self.type = type
        self.color = color
        self.temparment = temparment

    def trainable(self):
        print(f'{self.type} is a trainable dog')

    def psych_analysis(self):
        print(f'{self.temparment} is a great dog for kids')


my_dog = Dog('schnauzer', 'black', 'loyal')
print(f"my favorite dog breed is a {my_dog.type}")
print(f'my dog is {my_dog.color}')
