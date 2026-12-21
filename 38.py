# Exercise 38: Number Pyramid Pattern

rows = int(input("Enter a number: "))

for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end="")

    for k in range(1, i+1):
        print(k, end="")

    for k in range(i-1, 0,-1):
        print(k, end="")

    print()