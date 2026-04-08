# write a loop that prompts user to enter a series of pizza toppings
message = "what is your favorite pizza topping?\n"
message += "please think before you reply... "


while True:
    pizza_topping = input(message)
    # print message saying you'll add the topping to their pizza
    if pizza_topping == "quit":
        break
    else:
        print(f"We will add {pizza_topping} to your pizza\n")
