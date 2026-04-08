# car = 'Audi'
# print(car == 'audi')

# car = 'jaguar'
# print(car == 'audi')

# car = 'JAGUAR'
# print(car.lower() == 'jaguar')

# anton = 33
# andrew = 67
# anna = 55
# julia = 42
# katya = 45

# print(anton + anna > andrew + julia)
# print(julia >= anton)
# print(anton==julia)
# print(anton >= julia or andrew > anna)
# print(andrew>anton and katya>=julia)

# li = [y for y in range(1,6)]
# print(li)

#go through l2 and add all numbers not in l1 to l1

#print l2

#individual lesson = 100
#semi private = 60
#group lesson = 40
#clinic = 30

individual_lesson = 100
semi_pri = 60
group_lesson = 40
clinic = 30

lesson = 30

if lesson == individual_lesson:
    print(f'cost of your lesson is ${individual_lesson}')
elif lesson == semi_pri:
    print(f'cost of your lesson ${semi_pri}')
elif lesson == group_lesson:
    print(f'cost of your lesson ${group_lesson}')
elif lesson == clinic:
    print(f'cost of your lesson is ${clinic}')
else:
    print(f'invalid lesson type')










