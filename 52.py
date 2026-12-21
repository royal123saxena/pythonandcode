# Exercise 52: Find Missing Numbers in a List

numbers = [1, 2, 4, 6, 7, 10]

missing_number = []

for num in range(min(numbers), max(numbers)+1):
    if num not in numbers:
        missing_number.append(num)
    
print("Numbers: ", numbers)
print("Missing Number: ", missing_number)