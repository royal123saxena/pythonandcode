# Exercise 56: Find the Most Frequent Element in a List

numbers = [10, 20, 10, 30, 20, 10, 40, 10, 10, 10]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

most_frequent = None
highest_count = 0

for num, count in frequency.items():
    if count > highest_count:
        highest_count = count
        most_frequent = num

print("Most frequent: ", most_frequent)
print("Highest count: ", highest_count)