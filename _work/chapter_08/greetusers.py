def greet_users(names):
    for name in names:
        print(f"Hello, {name.title()}")


usernames = ["sarah", "john", "tony"]
greet_users(usernames)
