# membership operators = used to test whether a value or variable is found in a sequence
#                        (string, tuple, set, or dictionary)
#                        1. in 
#                        1. not in

word = "apple"
letter = input("guess a letter in the secret word: ")
if letter not in word:
    print(f"{letter} was not found")
else:
    print(f"there is a {letter}")
print()

students = {"spongebob", "patrick", "sandy"}
student = input("enter the name of a student: ")
if student in students:
    print(f"{student} was not found")
else:
    print(f"{student} is a student")
print()

grades = {"sandy": "a", 
          "squidward": "b", 
          "spongebob": "c",
          "patrick": "d"}
student = input("enter the name of a student: ")
if student in grades:
    print(f"{student}'s grade is {grades[student]}")
else:
    print(f"{student} was not found")
print()

email = "brocode@gmail.com"
if "@" in email and "." in email:
    print("valid email")
else:
    print("invalid email")