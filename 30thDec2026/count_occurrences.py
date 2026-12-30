"""
Given an array of integers, count the number of occurrences of the maximum number

"""

arr = [3, 7, 2, 7, 5, 7, 1]

max_num = arr[0]
count = 0

for i in range(len(arr)):
    if arr[i] > max_num:
        max_num = arr[i]
        count = 1
    elif arr[i] == max_num:
        count += 1

print(count)
