users = [
    {"name": "Ivan", "age": 18, "active": True},
    {"name": "Anna", "age": 16, "active": False},
    {"name": "Oleg", "age": 21, "active": True},
    {"name": "Egor", "age": 17, "active": True}]

for user in users:
    print(user["name"].upper())

adults = list(filter(lambda u: u["age"] >= 18, users))
print(adults)