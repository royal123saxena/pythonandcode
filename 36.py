# Exercise 36: Reverse Alphabet Triangle

rows = int(input("Enter a number: "))

for i in range(rows, 0, -1):
    for j in range(i):
        print(chr(65 + j), end="")
    print()