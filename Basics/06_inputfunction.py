#  Right way to write input function
a=input("Enter a number: ")
b=input("Enter another number: ")
c=int(a)+int(b)
print(c)


# Dont do this in input function
a= input("Enter a number: ")
b= input("Enter b number: ")
print("Enter a number :",a)
print("Enter a number :",b)
print("Sum of two numbers is :",a+b)
