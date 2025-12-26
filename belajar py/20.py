import random



pin = ''.join(map(str, random.choices(range(1, 10), k=3)))
print("PIN acak 3 digit:", pin)