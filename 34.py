# Exercise 34: Binary Number Triangle

rows = int(input("Enter a number: "))

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        if (i+j) % 2 == 0:
            print("1", end=" ")
        else:
            print("0", end=" ")
    print()