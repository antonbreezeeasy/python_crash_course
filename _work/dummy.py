# print numbers in a loop using user selected parameters:
# start, stop, step
while True:
    start = int(input("what number would you like to start from? "))
    stop = int(input("enter number to stop "))
    step = int(input("enter step "))

    print(
        f"""you entered.... 
        start: {start}
        stop: {stop}
        step:{step}"""
    )
    answer = input("are you satisfied with this? yes or no: ")
    if answer == "yes":
        break


x = start
# loop while x less than 11
# print x
# increment x by 1
while x < stop:
    print(x)
    x = x + step
