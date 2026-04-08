# # usernames = ['anton', 'andrew', 'anna', 'sarah', 'rico', 'pepe', 'admin']
# usernames = []
# if usernames:
#     for user in usernames:
#         if user == 'admin':
#             print(f'Hello {user}, would you like to see a status report')
#         else:
#             print(f'Hello {user}, thank you for logging in again?')
# else:
#     print('We need to find some users!')



current_users = ['Anton', 'andREY', 'anna', 'sarah', 'rico']
new_users = ['john', 'andrew', 'fred', 'sarah', 'joey']
current_users_lower = current_users[:]

counter = 0
for user in current_users_lower:
    current_users_lower[counter] = user.lower()
    counter = counter + 1

print(current_users_lower)

for user in new_users:
    if user in current_users:
        print(f'{user} will need to enter a new username')
    else:
        print(f'username is available')
