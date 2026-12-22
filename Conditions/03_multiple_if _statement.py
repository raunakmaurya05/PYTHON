a = int(input("Enter Your Age : "))

if( a%2==0 ) :
    print("Even")

if(a>=18) :
    print("yes")

if(a>18) :
    print("You are above the age of consent :")
    print("Good For You")

elif(a<0):
    print(" You are entered negative number which is invlaid ")

elif(a==0):
    print("You are entered 0 which is invalid ")
else :
    print("You are below the age of concent : ")

print(" !! CODE ENDED !!")