rico = 'dog'
print('Is rico == "dog"? I predict true')
print(rico == 'dog')

dell = 'laptop'
print('Is dell == laptop?? I predict true')
print(dell=='laptop')

home_address = 'Gorrrrmley'
print('Is home_address == Gorrrrmley? I predict False')
print(home_address == 'Gormley')

favorite_dog = 'Obie'
print("Is my dad's favorite_dog == Obie??? I predict false")
print(favorite_dog== 'Angel')

numbers=[number for number in range(1,21)]
odds = []
evens = []
print(numbers)

#for each number in the list 
for number in numbers:
    #if number is odd, print number is odd
    if number % 2 == 1:
        print(f'{number} is odd')
        odds.append(number)
    #if number is even, print number is even
    if number % 2 == 0:
        print(f'{number} is even')
        evens.append(number)
#print the number and the word odd or even depeding on the number
print(f'Here is my odd list: {odds}')
print(f'Here is my even list: {evens}')