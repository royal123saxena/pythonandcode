# Exercise 49: Rotate a List to the Left by One Position

numbers = [10, 20, 30, 40, 50]
print("Original: ", numbers )

first = numbers.pop(0)

numbers.append(first)

print("Rotated List: ", numbers)