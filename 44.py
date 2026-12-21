# Exercise 44: Find the Largest and Smallest Number in a List

numbers = [45, 12, 78, 23, 9, 56]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Number: ", numbers)
print("Largest: ", largest)
print("Smallest: ", smallest)