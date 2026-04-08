alien_color = 'red'
if alien_color == 'green':
    print('you just earned 5 points')
elif alien_color == 'yellow': 
    print('you just earned 10 points')
elif alien_color == 'red': 
    print('you just earned 15 points')
else:
    print('you get no points wawawiwa')

age = 45

if age < 2:
    print('you are a baby')
elif age >= 2 and age < 4:
    print('you are a toddler')
elif age >= 4 and age < 13:
    print('you are a kiddo')
elif age >= 13 and age < 20:
    print('you are a teenager')
elif age >= 20 and age < 65:
    print('you are a adult')
elif age >= 65:
    print('you are a elder')
else:
    print('papa is a control freak')

# favorite_fruits = ['ban', 'app', 'blue', 'mang', 'orange']

# if 'ban' in favorite_fruits:
#     print('you really like bannanas')
# if 'ban' in favorite_fruits:
#     print('you really like bannanas')
# if 'ban' in favorite_fruits:
#     print('you really like bannanas')

store = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'mango']
shopping_list = ['blueberry', 'mango', 'orange']

for fruit in shopping_list:
    if fruit in store:
        print(f'buy these {fruit} and put them in my fruit basket for mahhh wife')
    else:
        print(f'I did not find this {fruit} in store')









