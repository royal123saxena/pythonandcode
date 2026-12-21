# Exercise 39: Find Duplicate Elements in a List

numbers = [10, 20, 10, 30, 20, 50, 30, 50]

duplicate = []

for i in numbers:
    if numbers.count(i) > 1 and i not in duplicate:
        duplicate.append(i)

print("Original List: ", numbers)
print("Duplicate List: ", duplicate)