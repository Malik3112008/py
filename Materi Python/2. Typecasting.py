# Typecasting = the process of converting a variable from one data to another
#               str(), int(), float(), bool()
name = "Bro code"
name0 = ""
age = 25
gpa = 3.2
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

age = str(age)
print(type(age))

name = bool(name)
print(name)

name0 = bool(name0)
print(name0)

age = str(age)
age += "1"
print(age)

age = int(age)
age += 1
print(age)