# if = Do some code only IF some is True
#      Else do something else
print("Type : int")
age = int(input("Enter your age: "))
if age >= 100:    
    print("You are too old to sign up")
elif age >= 18 :
    print("You are now signed up!")
elif age < 0:
    print("You haven't been born yet!")
else:
    print("You must be 18+ to sign up")

print("\nType : str")
response = input("Would you like food? (y/n): ")
if response == "y":
    print("Have some food!")
else:
    print("No food for you!")

print("\ncheck name")
name = input("Enter your name: ")
if name == "":
    print("You did not type in your name!")
else:
    print(f"Hello {name}")

print("\ntype : Bool")
online = True
if online:
    print("The user is online")
else:
    print("The user is offline")