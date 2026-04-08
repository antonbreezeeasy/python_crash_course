from classes import Dog

dog1 = Dog('rico', 'schanuzer', 'apples')
dog2 = Dog('pepe', 'schnauzer', 'kibble')
dog3 = Dog('obie', 'aussie', 'meat')
dog4 = Dog('angel', 'hound', 'bones')

print(dog1.name, 'likes', dog1.diet)
dog1.bark()
dog2.sit()



def run_restaurants():
    r1 = Restaurant('Maydan','Medditeranean', 'D.C.')
    print(vars(r1))
    restaurant_list=list()

    for i in range(1000):
        restaurant_list.append(Restaurant('Sal Italian Kitchen','Italian'))

    print(f'number of restuarants: {len(restaurant_list)}')
    print(restaurant_list)

    for restaurant in restaurant_list:
        pp(vars(restaurant), compact=True, sort_dicts=True)



    matuba = Restaurant('Matuba', 'Sushi')

    print('matuba:',vars(matuba))

    print(matuba.restuarant_name)
    print(matuba.cuisine_type)
    matuba.describe_restaurant()
    matuba.open_restaurant()
