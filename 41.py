# Exercise 41: Find the Frequency of Each Element in a List

numbers = [10, 20, 30, 30, 20, 10, 40, 50, 50]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1

for num, count in frequency.items():
        print(num, "appears", count, "times")