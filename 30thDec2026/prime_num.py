"""

Given a number, check if it's a prime number or not. 

"""

n= int(input(" "))
if n==1:
    print("not prime")
elif n==2:
    print("prime")
elif n%2==0:
    print("not prime")    
else:
    result="ture"
    for i in range(3,int(n**0.5)+1,2):
        if n%i==0:
            result="false"
            break
    if result=="ture":
        print("prime")
    else:
        print("not prime")                   