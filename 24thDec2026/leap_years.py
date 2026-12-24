"""

Given an array of years, print all the years that are leap years. (5M) 
A year is a leap year if it meets either of these conditions 
Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).


"""

years = [1600, 1700, 1996, 2000, 2023, 2024,2013,2008]

for i in range(len(years)):
    year = years[i]
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(year)
