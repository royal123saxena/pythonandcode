# Exercise 13: Count the Number of Digits

num = int(input("Enter a number: "))

count = 0

while num > 0:
    digit = num % 10
    count = count + 1
    num = num // 10

print("total digit: ", count)