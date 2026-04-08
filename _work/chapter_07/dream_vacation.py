# create empty dictionary to store results
travel_results = {}


def print_dictionary(dict):
    for name, response_list in dict.items():
        print(f"{name.title()} would like to travel to: ")
        for answer in response_list:
            print("\t", answer)


while True:
    # ask user what their name is
    name = input("what is your name? \n--> ")
    # ask user where would you like to go?
    response = input("where would you like to travel to? \n--> ")
    # 1. if user exists add their response to the list d[name].append(response)
    if name in travel_results:
        travel_results[name].append(response)
    # 2. new user - add user and their response to the list d[name] = [response]
    else:
        travel_results[name] = [response]

    if input("would you like to continue?") == "no":
        break

    # print out the name and response

print_dictionary(travel_results)

dictionary1 = {"cow": ["grass", "corn"], "dog": ["kibble", "steak"]}

print_dictionary(dictionary1)
