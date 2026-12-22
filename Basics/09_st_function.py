name = "Raunak"
name2 = "raunak"
txt3 = "hello world"
print(len(name))
print(name.endswith("nak"))
print(name.startswith("Raun"))
print(name2.capitalize())
print(txt3.find("world"))
myname = "Raunak"
age = 21
print("My name is {} and I am {} year old ".format(myname, age))
print("Raunak3".isalnum())
print("Raunak 3".isalnum()) #space not allowed in isalnum
print("Raunak".isalpha())
print("RAunak3".isalpha()) #didgits or number is not alowed in isalpha
print("123".isdigit())
print("123".isdecimal())
print("Raunak".islower())
print("RAUNAK".isupper())
txt ="Will India won the 2027 world cup"
print(txt.replace("Will India", "India will"))  # string is immutable so it will not change the original string but it will return a new string with the replaced value
txt2 = " Banana ,Apple ,Orange"
print(txt2.split(","))
txt4 = "  Raunak  "
print(txt4.strip())
txt5 = "python is fun"
print(txt5.title())
txt6 = "Python is FUN"
print(txt6.swapcase())
words = ["Raunak", "is", "a", "good", "boy"]
print(" ".join(words))
