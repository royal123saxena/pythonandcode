# Exercise 57: Find All Elements That Appear Only Once

numbers = [10, 20, 10, 30, 40, 40, 50, 50]

unique = []

for num in numbers:
    if numbers.count(num) == 1:
        unique.append(num)

print("Unique element: ", unique)