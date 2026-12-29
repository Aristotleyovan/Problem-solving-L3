"""
You are given the Electricity Meter Reading for the N months inside a list. 
You need to find out the Final Bill Amount for the three months.

"""
meter_reading = [100, 250, 450, 700]
n = int(input())
final_bill = 0

for i in range(1, n + 1):
    units = meter_reading[i] - meter_reading[i - 1]
    final_bill = (final_bill + units) * n

print(final_bill)

