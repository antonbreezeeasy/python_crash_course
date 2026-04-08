from printing_functions import print_designs, move_from_unprinted_designs_to_completedmodels
# import printing_functions as pf


# def print_designs(design_list):
#     for design in unprinted_designs:
#         print(f"Printing Model: {design}")


# def move_from_unprinted_designs_to_completedmodels(unprinted_designs, completed_models):
#     l1 = unprinted_designs[:]
#     while l1:
#         # model = unprinted_designs.pop()
#         completed_models.append(l1.pop())


# def print_completed_models(completed_models):
#     while completed_models:
#         print(f"Completed model: {completed_models.pop()}")

unprinted_designs = ["iphone", "ps5", "xbox"]
completed_models = []


print("unprinted designs before")
print_designs(unprinted_designs)
move_from_unprinted_designs_to_completedmodels(unprinted_designs, completed_models)
# print_designs(completed_models)

print("uprinted designs after")
print_designs(unprinted_designs)
