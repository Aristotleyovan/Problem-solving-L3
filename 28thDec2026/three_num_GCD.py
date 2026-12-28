"""
Find GCD between 3 numbers (5 marks)

"""

a=int(input(""))
b=int(input(""))
c=int(input(""))

gcd=1
if a<b or a<c:
     min_val=a
elif b<a or b<c:
      min_val=b
else:
     min_val=c
for i in range (1,min_val+1,+1):
      if a % i==0 and b % i==0 and c % i==0:
          gcd=i
print(gcd)     