number = input("what is your favorite number?")
number = int(number)
if number % 10 == 0:
    print(f'The {number} is a multiple of ten')
else:
    print(f'{number} is not a multiple of ten')

