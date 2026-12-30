"""
Given a string, write a program to count and print the total number of vowels (a, e, i, o, u)
present in the string. Consider both uppercase and lowercase vowels.

"""

text = input()
count = 0

for i in range(0,len(text),+1):
    ch = text[i]
    if (
        ch == "a"
        or ch == "e"
        or ch == "i"
        or ch == "o"
        or ch == "u"
        or ch == "A"
        or ch == "E"
        or ch == "I"
        or ch == "O"
        or ch == "U"
    ):
        count += 1

print(count)