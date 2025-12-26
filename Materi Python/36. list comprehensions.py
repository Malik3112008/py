# list comprehensions = A concise way to create lists in python
#                       compact and easier to read then traditional loops
#                       [expresion for value in iterable if condition]

doubles = []
for x in range(1,11):
    doubles.append(x * 2)
print(doubles)

double = [x * 2 for x in range(1,11)]
print(double)
triple = [y * 3 for y in range(1,11)]
print(triple)
square = [z * z for z in range(1,11)]
print(square)

fruits = [fruit.upper() for fruit in ["apple", "orange", "banana", "coconut"]]
print(fruits)

fruits = ["apple", "orange", "banana", "coconut"]
fruit_chars = {fruit[0] for fruit in fruits}
print(fruit_chars)

numbers = [1, -2, 3, -4, 5, -6, 7, -8]
positive_nums = [num for num in numbers if num>= 0]
negative_nums = [num for num in numbers if num<= 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums = [num for num in numbers if num % 2 == 1]
print(positive_nums)
print(negative_nums)
print(even_nums)
print(odd_nums)

grades = [85, 42, 79, 90, 56, 61, 30]
passing_grades = [grade for grade in grades if grade >= 60]
print(passing_grades)