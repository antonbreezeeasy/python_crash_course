def make_car(manufacturer,model,**kwargs):
    kwargs['make'] = manufacturer
    kwargs['model'] = model
    return kwargs

car = make_car('subaru', 'forester', color='blue', rims='they spinning', hydrolics='yes', cost=999999999)
print(car)
