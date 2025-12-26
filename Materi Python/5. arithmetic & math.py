friends = 19277

# friends = friends + 1
# friends += 1
# friends = friends - 2
# friends -= 2
# friends = friends * 3
# friends *= 3
# friends = friends / 2
# friends /= 2
# friends = friends ** 2
# friends **= 2
remainder = friends % 2

print(remainder)

x = 3.14
y = 4
z = 5

# result = round(x)
# result = abs(y)
# result = pow(4, 3)
# result = max(x, y, z)
result = min(x, y, z)
print(result)

import math

x = 9

print(math.pi)
print(math.e)
result = math.sqrt(x)
result1 = math.ceil(x)
result2 = math.floor(x)

print(result)


print("C = 2πr")
radius = float(input("Enter the radius of a circle: "))
circumference = 2 * math.pi * radius
print(f"The circumference is: {round(circumference, 2)}cm")

print("\nA = πr²")
radius = float(input("Enter the radius of a circle: "))
area = math.pi * pow(radius,2)
print(f"The area of the circle is: {round(area, 2)}cm²")

print("\nC = √a² + b²")
a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = math.sqrt(pow(a,2)+pow(b,2))
print(f"Side C = {c}")

# Exercise 1 Rectangle Area Cacl

length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

area = length * width

print(f"The area is: {area}cm")

# Exercise 2 shopping cart program

item = input("what item would you like to buy?: ")
price = float(input("What is the price?: "))
quantity = int(input("how many would you like?: "))
total = price * quantity
print(f"You have bought {quantity} x {item}/s")
print(f"Your total is: ${total}")