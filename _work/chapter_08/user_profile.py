def build_profile(first,last,**user_info):
    """Build a dictionary continaing everything we know about a user"""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein')
user_profile_anton = build_profile('anton', 'kovrigin', favorite_food='burger', sport=['tennis','volleyball','football'])
# print(user_profile)
print(user_profile_anton)
