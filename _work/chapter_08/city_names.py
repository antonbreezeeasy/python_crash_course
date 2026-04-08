def city_country(city="", country=""):
    return f'"{city.title()}, {country.title()}"'


def ugly_printing():
    print(city_country("tashkent", "uzbekistan"))
    print(city_country("uzbekistan", "tashkent"))
    print(city_country(country="uzbekistan", city="tashkent"))
    print(city_country())
    city_country("samarkand", "uzbekistan")
    city_country("bogota", "uzbekistan")


ugly_printing()
