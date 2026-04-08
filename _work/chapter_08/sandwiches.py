def sandwich(*items):
    x = ''
    for item in items:
        x = x + item + ',' ' '
    x = x[:-1]
    print('I would like the following on my sandwich:', x[:-1])

sandwich('pepper', 'salt', 'turkey')