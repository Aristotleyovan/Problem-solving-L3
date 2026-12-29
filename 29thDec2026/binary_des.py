"""


Binary search: print the number of comparisons in descending order 

"""

num = [60, 50, 40, 30, 20, 10]

if len(num) == 0:
    print(0)
else:
    asc = []
    for i in range(len(num)):
        asc = [num[i]] + asc
    target = int(input())
    left = 0
    right = len(asc) - 1
    comparisons = 0
    while left <= right:
        comparisons += 1
        mid_idx = (left + right) // 2

        if target == asc[mid_idx]:
            break
        if target < asc[mid_idx]:
            right = mid_idx - 1
        if target > asc[mid_idx]:
            left = mid_idx + 1

    print(comparisons)