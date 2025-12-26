# keyword arguments = an argument by an identifier
#                     helps with readability
#                     order of arguments doesn't matter
#                     1. postional 2. default 3. KEYWORD 4. arbitrary

def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")
hello("Hello", tittle="Mr.", first="spongebob", last="squarepants")

for x in range(1, 11):
    print(x, end=" ")

print("1", "2", "3", "4", "5", sep="-")

def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"
phone_num = get_phone(country=1, area=123, first=456, last=7890)
print(phone_num)