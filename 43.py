# Exercise 43: Remove Duplicates from a List Without Using set()

numbers = [10, 20, 10, 30, 20, 40, 50]

unique_number = []

for num in numbers:
    if num not in unique_number:
        unique_number.append(num)

print("Original: ", numbers)
print("Unique Number: ", unique_number)