# create a list of people with name, age, and weight each person as a tuple
# [(anton, 33, 200), (andrew, 67, 240), ...]
anton = 'anton', 33, 200 
andrew = 'andrew', 67, 240
eiichiro = 'eiichiro', 33, 300
sergio = 'sergio', 69, 700

peeps = [anton,andrew, eiichiro, sergio]
print(peeps)

# loop through the list and for each person print message depending on their weight:
for peep in peeps:
    name, age, weight = peep
    print(f'\nhello {name.title()}')
    if weight < 205:
        print(f'you are in good shape for {age}, bro')
    if weight > 205 and weight < 240:
        print(f"you are in decent shape for {age}, bro")
    if weight > 240:
        print(f'you are in bad shape for {age+5}, bro')
    

# if < 205 you are in good shape if < 240 you are okay else find some ozempic