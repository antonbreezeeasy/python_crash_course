from pprint import pp

class Restaurant:
    def __init__(self,name,type,state='Colorado'):
        self.restuarant_name = name
        self.cuisine_type = type
        self.number_served = 0
        self.state = state
        self.city = 'bethesda'
        self.owner = 'kim jun oon'
        self.mafia_boss = 'tony soprano'

    def describe_restaurant(self):
        print(self.restuarant_name, self.cuisine_type)

    def open_restaurant(self):
        print(f'{self.restuarant_name} is now open!!!')

    # def read_amount_restaurant_served(self):
    #     print(f'There are {self.set_number_served} people served in the restaurant')

    def set_number_served(self, number):
        self.number_served = number

    def increment_number_served(self,increment):
        self.number_served += increment



r1 = Restaurant('Matuba','Sushi')
r2 = Restaurant('Vace','Pizza')
r3 = Restaurant('Burger King','American','Washington')
restaurant = Restaurant('Chipotle','Mexican',) 

print(restaurant.number_served)
restaurant.increment_number_served(100)
print(restaurant.number_served)
# print(f'We had {restaurant.number_served} customer served today.')



# print(f'now number served is {restaurant.number_served}')
# restaurant.number_served = 15
# print(f'after calling number 15 number served is {restaurant.number_served}')
# restaurant.set_number_served(100)
# print(f'after calling set number served: {restaurant.number_served}')


# lor = []
# lor.append(r1)
# lor.append(r2)
# lor.append(r3)

# for r in lor:
#     r.describe_restaurant()

# [r.describe_restaurant() for r in lor]


