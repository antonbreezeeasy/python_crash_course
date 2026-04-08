def f(**kwargs):
    for k in kwargs.keys():
        if k == "anton":
            print(f"{k} loves coffee")
        elif k == "chiquita":
            print(f"{k} loves dermatology")
        else:
            print(kwargs[k])


f(anton=3, sarah=5, andrew=999, natasha=555, chiquita=901)
