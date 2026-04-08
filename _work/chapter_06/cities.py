#make a dictionary called cities
#three cities as keys in your dictionary
#add country the city is in, approximate population, and fact
#about the city
cities = {}
cities['monte carlo'] = {'country': 'monaco', 'population': 332_222_111, 
                         'fact': 'This city has the wealthiest ppl'} 
cities['bogota'] = {'country': 'colombia', 'population': 112_222_111, 
                         'fact': 'This city has the most passionate ppl'} 
cities['moscow'] = {'country': 'russia', 'population': 111, 
                         'fact': 'This city has the worst ppl'}

# print the name of each city and the information you have about each one
for k,v in cities.items():
    print(f'{k}:')
    for x,y in v.items():
        print(x,y)

for item in cities.items():
    print(item)




