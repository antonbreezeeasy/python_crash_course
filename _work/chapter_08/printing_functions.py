def print_designs(design_list):
    for design in unprinted_designs:
        print(f"Printing Model: {design}")


def move_from_unprinted_designs_to_completedmodels(unprinted_designs, completed_models):
    l1 = unprinted_designs[:]
    while l1:
        # model = unprinted_designs.pop()
        completed_models.append(l1.pop())