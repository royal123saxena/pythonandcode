# Exercise 21: Find the LCM of Two Numbers

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

a = num1
b = num2

while num2 != 0:
    remainder = num1 % num2
    num1 = num2
    num2 = remainder

gcd = num1

lcm = (a * b) // gcd

print("LCM: ", lcm)