# rivers= {
#         'nile': 'egypt',
#         'potomac': 'united states',
#         'amazon': 'colombia'
#         }

# for k,v in rivers.items():
#     print(f'The {k.title()} runs through {v.title()}')

# for k in rivers.keys():
#     print(f'{k.title()}')

# for v in rivers.values():
#     print(f'{v.title()}')


favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }
#create a second list with recurring names from dictionary
list_of_people = ['jen','sarah', 'jeff', 'anton', 'reeks', 'peeps']

#loop through list of people
for person in list_of_people:
#if they have taken the poll print message thanking them for responding
    if person in favorite_languages.keys():
        print(f"{person} thank you for responding")
#else print a message inviting them to take the poll
    else:
        print(f"{person} take the poll, bruh!")




# for k in favorite_languages.keys():
#     if list_of_people == k:
#         print(f'{k} thank you for responding')
#     elif k not in list_of_people:
#         print(f'{k} take the poll')


