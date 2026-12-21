# Exercise 47: Separate Even and Odd Numbers from a List

numbers = [10, 15, 20, 25, 30, 35]

even_number = []
odd_number = []

for num in numbers:
    if num % 2 == 0:
        even_number.append(num)
    else:
        odd_number.append(num)

print("Numbers: ", numbers)
print("Even Numbers: ", even_number)
print("Odd Numbers: ", odd_number)