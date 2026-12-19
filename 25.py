# Exercise 25: Inverted Right Triangle Pattern

rows = int(input("Enter a number: "))

for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()