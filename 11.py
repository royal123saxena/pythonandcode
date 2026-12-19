# Exercise 11: Factorial of a Number
# Write a Python program to calculate the factorial of a given number.

num = int(input("Enter a Number: "))

factorial = 1

for i in range(1, num+1):
    factorial = factorial * i

print("Factorial: ", factorial) 