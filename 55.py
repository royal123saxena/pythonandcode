# Exercise 55: Find the Difference Between Two Lists

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

difference1 = []
differnece2 = []

for num in list1:
    if num not in list2:
        difference1.append(num)

for num in list2:
    if num not in list1:
        differnece2.append(num)

print("Elements in list 1 but not in list 2: ", difference1)
print("Elements in list2 but not in list 1: ", differnece2)

difference_list = difference1 + differnece2
print("difference list: ", difference_list)