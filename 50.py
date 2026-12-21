# Exercise 50: Rotate a List to the Right by One Position

numbers = [10, 20, 30, 40, 50]

last = numbers.pop()

numbers.insert(0, last)

print("Original: ", [10, 20, 30, 40, 50])
print("Rotated list: ", numbers)