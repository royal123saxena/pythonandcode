# Exercise 35: Alphabet Triangle Pattern

rows = int(input("Enter a number: "))

for i in range(1, rows+1):
    for j in range(i):
        print(chr(65+j), end="")

    print()