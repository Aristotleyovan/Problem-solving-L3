"""
Given an array containing the marks of students, print all the marks greater than or equal to 40.

Input: [25, 65, 80, 35, 90, 40]

"""
marks=[]
students=[25, 65, 80, 35, 90, 40]
for i in range(len(students)):
  if students[i] >= 40:
        marks.append(students[i])

print(marks)