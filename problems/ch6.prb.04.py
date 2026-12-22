n = int(input("Enter Your Number :"))

for i in range(2,n) :
    if(n%i) == 0 :
        print("Number is Not Prime")
        break
else :
    print("it is a prime number")