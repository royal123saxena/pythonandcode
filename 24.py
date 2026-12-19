# Exercise 24: Print Star Pattern (Right Triangle)

rows = int(input("Enter a number: "))

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()
