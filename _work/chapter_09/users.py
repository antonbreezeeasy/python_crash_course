class User:

    def __init__(self, first_name, last_name, height, weight, eye_color, login_attempts = 0):
        self.first_name = first_name
        self.login_attempts = login_attempts
        self.last_name = last_name
        self.height = height
        self.weight = weight
        self.eye_color = eye_color

    def describe_user(self):
        print(f'This is a summary of the user: {self.first_name}{self.last_name}\
              {self.eye_color}{self.height}{self.weight}')
        
    def greet_user(self):
        print(f'Hello {self.first_name} you are such a lovely person.')
    
    def increment_login_attempts(self,increment=1):
        self.login_attempts += increment

    def reset_login_attempts(self):
        self.login_attempts = 0

p1 = User('anton', 'kovrigin', 6, 205, 'blue',)
p2 = User('andrew', 'kovrigin', 6, 180, 'grey')
p3 = User('sarah', 'kovrigin', 6, 400, 'brown')
p4 = User('natasha', 'kovrigin', 6, 91, 'red')
print(f'{p1.login_attempts}')

p1.increment_login_attempts()
p1.increment_login_attempts()
p1.increment_login_attempts()

print(f'{p1.login_attempts}')

p1.reset_login_attempts()
print(f'{p1.login_attempts}')


# p1.describe_user()
# p2.describe_user()

# p1.greet_user()
# p2.greet_user()