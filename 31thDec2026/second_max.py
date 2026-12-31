"""
Find the second maximum in an array of integers assume all elements are unique and no element is repeated again. 
"""

num=[88,92,95,87,43,90,29]
first_max=num[0]
second_max=0
for i in range (1,len(num),+1):
    if num[i] > first_max:
        second_max=first_max
        first_max=num[i]
    elif num[i]>second_max:
        second_max=num[i]
print(second_max)            