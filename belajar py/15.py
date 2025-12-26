def operasi_math(operator, x ,y):
    if operator == '+':
        return x + y
    elif operator == '-':
        return x - y
    elif operator == '*':
        return x * y
    elif operator == '/':
        return x / y
    
operator = input('operator >> (+, -, *, /)')

v1 = int(input("v1 >> "))
v2 = int(input("v2 >> "))

print(operasi_math(operator,v1, v2))