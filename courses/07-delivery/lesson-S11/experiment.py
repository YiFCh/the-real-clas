from math import ceil

values = sorted([8,3,2,5])
print(values[ceil(len(values)*0.95)-1])
