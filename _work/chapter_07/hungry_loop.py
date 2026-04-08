# answer = ''
# #loop: while answer != no
# while True: #answer != 'no':
#     #ask user if they are hungry
#     answer = input('Are you hungry?\nyes\nno\n=>  ').strip().lower()
#     # if answer is yes then print message 'here's some food'
#     if answer == 'yes':
#         print('here is some food')
#     # if no then print message 'I am glad you are full' and exit the loop
#     elif answer == 'no':
#         print('I am glad you are full')
#         break
#     else:
#         print('I told you to answer yes or no ne ebi mozgi')

number = 0
# loop 1-100
while number <= 100:
    # when you get to 50 you exit the loop
    if number % 10 == 0 and number != 0:
        answer = input(
            f"\n{number} is a multiple of 10\ndo you want to quit?\nyes\nno => "
        )
        if answer == "yes":
            print("exiting the program\n")
            break
    number += 1
