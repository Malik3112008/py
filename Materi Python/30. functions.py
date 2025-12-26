# function = A block of reusable code
#            place() after the function name to invoke it

def happy_birthday(name, age):
    print(f"Happy birthday to you! {name}")
    print(f"you are {age} years old!")
    print("Happy birthday to you!")
    print()

happy_birthday("bro", "38")
happy_birthday("steve", "29")
happy_birthday("joe", "40")

def display_invoice(username, amount, due_date):
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")
    
display_invoice("Brocode", 100.01, "01/02")

# return = statment used to end a function
#          and send a result back to the caller

def add(x, y):
    z = x + y
    return z

def subtract(x, y):
    z = x - y
    return z

def multiply(x, y):
    z = x * y
    return z

def divide(x, y):
    z = x / y
    return z

print(add(1, 2))
print(subtract(1, 2))
print(multiply(1, 2))
print(divide(1, 2))

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last
full_name = create_name("spongebob", "aquarepants")
print(full_name)

def gabung_nama(awal, akhir):
    awal = str(input("masukkan nama awal: ")).capitalize()
    akhir = str(input("masukkan nama akhir: ")).capitalize()
    akhir = awal + " " + akhir
gabung_nama()