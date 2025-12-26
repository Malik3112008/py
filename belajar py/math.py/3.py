import math

a, b, c = 1, -3, 2
diskriminasi = b**2 - 4*a*c
x1 = (-b + math.sqrt(diskriminasi)) / (2*a)
x2 = (-b - math.sqrt(diskriminasi)) / (2*a)

print(x1, x2)