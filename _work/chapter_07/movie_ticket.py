message = "What is your age? "
# if person is under three movie ticket is free
person_age = 0
while person_age <= 150:
    person_age = int(input(message))
    if person_age >= 120:
        print(f"{person_age} seems a little high!")
        continue
    elif person_age >= 65:
        print("you get senior discount, the price is 12$")
    # if the person's age is over 12 the ticket is 15 dollars
    elif person_age >= 12:
        print("The cost of our ticket is 15$")
    elif person_age <= 3:
        print("The cost of your ticket is free")

    if input("enter q to quit the program, anything else to continue \n---> ") == "q":
        break
