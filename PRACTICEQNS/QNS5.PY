def convert(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit 

temp = float(input("Enter Temperature in celsius : "))

result = convert(temp)
print("Temperature in Fahrenheit :", result)

