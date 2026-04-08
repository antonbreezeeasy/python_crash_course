programming_words = {
                    'tuple': 'set of values that are ordered and immutable',
                    'list': 'set of values ordered and mutable', 
                    'method': 'not sure what the definition of this is', 
                    'dictionary': 'key value pairs, keys are unique and mutable', 
                    'sets': 'uordered, mutable collection of unique elements'
                    }
# word = 'tuple'
# print(f'{word}: {programming_words['tuple']}\n')
# word = 'list'
# print(f'{word}: {programming_words['list']}\n')
# word = 'method'
# print(f'{word}: {programming_words['method']}\n')
# word = 'dictionary'
# print(f'{word}: {programming_words['dictionary']}\n')
# word = 'sets'
# print(f'{word}: {programming_words['sets']}\n')

# for k,v in programming_words.items():
#     print(f'{k}: {v}\n')

# print(programming_words.items())

for item in programming_words.items():
    print(f'{item[0]}: {item[1]}')
