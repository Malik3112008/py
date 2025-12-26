# format specifiers = {value:flags} format a value based on what
#                              flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad many spaces
# :< = left justify
# :> = right justify
# :^ = center again
# :+ = use a plus sign to indicate positive value
# := = place sign to lefmost postion
# :  = insert a space before postive numbers
# :, = coma separator

price1 = 3.14159
price2 = -987.65
price3 = 12.34

print(f"Price 1 is ${price1:10}")
print(f"Price 2 is ${price2:10}")
print(f"Price 3 is ${price3:10}")