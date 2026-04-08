# from my_functions import random_list_generator

# x = random_list_generator(50, 0, 10000000)

# print(x)

x = 3
def func():
    global x
    x = 100
    print('x inside:',x)

print('x before:',x)
func()
print('x after:',x)


