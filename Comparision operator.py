name = input("Enter your user name:")

if len(name) < 3:
    print("Name must be greater than 3 character")
elif len(name) > 50:
    print("Name must be less than 50 character")
else:
    print(f"The name {name} is ok.")