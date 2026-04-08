import random
def random_list_generator(size, start, stop):
    li = []
    for i in range(size):
        li.append(random.randint(start,stop))
    return li



