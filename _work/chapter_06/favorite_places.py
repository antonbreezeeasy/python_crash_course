# make a dictionary called favorite places
#use three names as keys in the dictionary
#add 1-3 favorite places for each name
favorite_places = {}
favorite_places['andrew'] = ['tashkent', 'san diego', 'myrtle']
favorite_places['sarah'] = ['new orleans',  'dc', 'memphis']
favorite_places['anton'] = ['milwaukee', 'rockville']
favorite_places['tim'] = 'gaithersburg', 'damascus', 'atlanta'
#loop through the dictionary
for key, value in favorite_places.items():
    #print each name and their favorite places
    print(key, value)
    print(f"{key.title()}'s favorite places:")
    for city in value:
        print(f"\t{city}")