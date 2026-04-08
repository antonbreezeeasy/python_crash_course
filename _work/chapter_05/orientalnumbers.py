numbers = list(range(1,10))
suffix = ''

for number in numbers:
    if number == 1:
        # print(f'{number}st')
        suffix = 'st'
    elif number == 2:
        # print(f'{number}nd')
        suffix = 'nd'
    elif number == 3:
        suffix = 'rd'
        # print(f'{number}rd')
    else:
        # print(f'{number}th')
        suffix = 'th'

    print(f'{number}{suffix}')
    

