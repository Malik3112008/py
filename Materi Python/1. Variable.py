# Variable = A container  for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains

# String
first_name = "Bro"
food = "Pizza"
email = "Bro123@fake.com"

print(f"\nHello {first_name}")
print(f"You like {food}")
print(f"Your email is: {email}")

# Integer
age = 25
quantity = 3
num_of_students = 30

print(f"\nYou are {age} years old")
print(f"You are buying {quantity} item")
print(f"Your clas has{num_of_students} students")

# Float
price = 10.99
gpa = 3.2
distance = 5.5

print(f"\nThe price is ${price}")
print(f"Your gpa is: {gpa}")
print(f"You ran {distance}km")

# Boolean
is_student = True
for_sale = False

if is_student:
    print("\nYou are a student")
else:
    print("you are NOT s student")

if for_sale:
    print("That item is for sale")
else:
    print("\nThat item is NOT available")

