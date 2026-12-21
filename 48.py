# Exercise 48: Find the Second Smallest Number in a List

numbers = [45, 12, 78, 23, 9, 56]

unique_number = list(set(numbers))

unique_number.sort()

print("Numbers: ", numbers)
print("unique number: ", unique_number)

second_smallest = unique_number[1]
print("Second Smallest: ", second_smallest)