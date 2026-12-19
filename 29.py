# Exercise 29: Repeated Number Triangle

row = int(input("Enter a number: "))

for i in range(1, row+1):
    for j in range(i):
        print(i, end="")
    print()