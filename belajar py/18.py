fahrenheit = float(input("masukkan suhu dalam fahrenheit : "))
print("suhu dalam fahrenheit : ", fahrenheit)
kelvin = (fahrenheit - 32) * 5 / 9 + 273.15
print("suhu adalah : ", kelvin, "kelvin")


kelvinn = float(input("masukkan suhu dalam kelvin : "))
print("suhu dalam kelvin : ", kelvinn, "kelvin")
fahrenheitt = (kelvinn - 273.15) * 9/5 + 32
print("suhu adalah : ", fahrenheitt, "fahrenheit")