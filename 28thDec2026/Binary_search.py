"""
Implement Binary search and print the number of comparisons done to find the element. 
Assume you start the comparison from the middle element.
"""

num = [10, 20, 30, 40, 50, 60]
target = int(input())
left = 0
right = len(num) - 1
position = -1
comparisons = 0

while left <= right:
    mid_idx = (left + right) // 2
    comparisons += 1
    if target == num[mid_idx]:
        position = mid_idx
        break
    if target < num[mid_idx]:
        right = mid_idx - 1
    if target > num[mid_idx]:
        left = mid_idx + 1

if position == -1:
    comparisons = 0

print(position, comparisons)

   
