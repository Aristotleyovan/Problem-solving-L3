"""
Given an array of strings, find the string that comes first alphabetically without using any library functions. 


"""

words = ["banana", "apple", "cherry", "apricot"]

first = words[0]

for i in range(1, len(words)):
    if words[i] < first:
        first = words[i]

print(first)