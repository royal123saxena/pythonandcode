# Exercise 54: Find the Intersection of Two Lists Without Using set()

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = []

for num in list1:
    for value in list2:
        if num == value and num not in common:
            common.append(num)

print("Common: ", common)