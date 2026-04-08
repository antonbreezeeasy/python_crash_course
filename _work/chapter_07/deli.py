# make a list called sandwich_orders
sandwich_orders = ["tuna", "turkey", "pastrami", "pastrami", "ham", "pastrami"]
# make an empty list called finished_sandwiches
finished_sandwiches = []
print("we are running out of pastrami")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"I made your {current_sandwich} sandwich")
    finished_sandwiches.append(current_sandwich)

for sandwich in finished_sandwiches:
    print(sandwich)


# as sandwiches are made, move it to the list of finished sandwiches

# once all sandwiches are made, print a message listing each sandwhich that was made
