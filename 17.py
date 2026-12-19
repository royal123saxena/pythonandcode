# Exercise 17: Print Prime Numbers

# for num in range(2, 101):
#     for i in range(2, num):
#         if num % i == 0:
#             break

#     else:
#         print(num, end=" ")

start = int(input("Enter starting number: "))
end = int(input("Enter last number: "))

for num in range(start, end+1):

    if num < 2:
        continue

    for i in range(2, num):
        if num % i == 0:
            break

    else:
        print(num, end=" ")