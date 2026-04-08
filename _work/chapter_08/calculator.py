# caculator app
def display_main_menu():
    print("Welcome to the calculator app!!!")

    # select what you want to do
    # there's a menu where you can add and subtract
    # press 1 for add and 2 for subtract
    result = int(
        input(
            "Enter \n1 for addition \n2 for subtraction \n3 for multiplication"
            " \n4 for division \n5 for 'quit' \n===> "
        ))
    return result
    
def get_user_input(number):
    # if you press 1 you get a new menu that says you are adding
    if result == 1:
        #keeping asking user numbers to add until he asks for result
        #display message 'sum of numbers' and show all numbers he entered equals result
        
       
    elif result == 2:
        print("subtraction")
        num1 = int(input("first number: "))
        num2 = int(input("second number: "))
        print(f"{num1} - {num2} = {subtraction(num1,num2)}")
    elif result == 3:
        print("multiplication")
        num1 = int(input("first number: "))
        num2 = int(input("second number: "))
        print(f"{num1} * {num2} = {multiplication(num1,num2)}")
    elif result == 4:
        print("division")
        num1 = int(input("first number: "))
        num2 = 0
        while num2 == 0:
            num2 = int(input("second number: "))
            if num2 == 0:
                print('0 is not divisable')
        print(f"{num1} / {num2} = {division(num1,num2)}")
    else:
        print("wrong input")

def addition():
        print("addition")
        num1 = int(input("first number: "))
        num2 = int(input("second number: "))
        print(f"{num1} + {num2} = {(num1 + num2)}")
        return n1 + n2

def addition1(numbers): #list of numbers
    return sum(numbers)


def subtraction(n1, n2):
    return n1 - n2


def multiplication(n1, n2):
    return n1 * n2


def division(n1, n2):
    return n1 / n2


# welcome to calculator
while True:
    result = display_main_menu()
    get_user_input(result)
    #display results
    if result == 5:
        print('goodbye')
        break
    


    
    # put in first number
    # put in second number
    # print result

    # same for subtraction


    # use two functions, one for addition, one for subtraction with two parameters in each one
