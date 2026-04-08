#create empty list 
pets = []
#create animal dictionary: kind of animal, owner
animal = {'breed': 'schnauzer', 'owner': 'sarah'}
#store this dictionary in a list called pets
pets.append(animal)
#create animal dictionary: kind of animal, owner
animal = {'breed': 'corgi', 'owner': 'andrew'}
#store this dictionary in a list called pets
pets.append(animal)
#create animal dictionary: kind of animal, owner
animal = {'breed': 'yasha', 'owner': 'anton'}
#store this dictionary in a list called pets
pets.append(animal)

#loop through list
for pet in pets:
#print everything you know about each pet
#print example: sarah owns a schnauzer
    print(f'{pet['owner']} owns a {pet['breed']}')