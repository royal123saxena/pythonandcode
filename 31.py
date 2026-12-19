# Exercise 31: Floyd's Triangle

rows = int(input("Enter a number: "))

num=1

for i in range(1, rows+1):
    for j in range(i):
        print(num, end=" ")
        num = num + 1
    print()