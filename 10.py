# Exercise 10: Sum of Natural Numbers
# Write a Python program to calculate the sum of numbers from 1 to a given number.

num = int(input("Enter a Number: "))

total = 0

for i in range(1, num+1):
    total = total + i

print("Sum: ", total)