# segitiga 
print("pola segitiga")
h = 5
for i in range(1,h + 1):
    for j in range(i):
        print("*", end=" ")
    print()

# piramida
print("\npola piramida")
u = 5
for i in range(1, u + 1):
    print(" " * (u-i) + "* " * i)

# segitiga terbalik
print("\npola segitiga terbalik")
y = 5
for i in range(y, 0, -1):
    for j in range (i):
        print("*", end=" ")
    print()