# conditional expression = A one-line shortcut for the if- else statment (ternary operator)
#                          print or assign one two values based on a condition
#                          X if condition else Y

num = 5
a = 6
b = 7
age = 13
temperature = 20
user_role = "Admin"

print("Postibe" if num > 0 else "Negative")
result = "EVEN" if num % 2 == 0 else "ODD"
max_num = a if a > b else b
min_num = a if a < b else b
status = "Adult" if age >= 18 else "child"
weather = "Hot" if temperature > 20 else "COLD"
access_level = "Ful Acces" if user_role == "Admin" else "Limited Access"

print(max_num) # according to variables