def divisibility(num) :
    if num%5==0 and num%3==0 :
        print(num ,"is Divisible by 5 & 3")
    else :
        print("Not Divisible")

num=int(input("Enter Number :"))
divisibility(num) 