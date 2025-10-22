my_list = [9, 1, 8, 2, 7, 3, 6, 4, 5]
print("Unsorted list:", my_list)

start_index = 0
for start_index in range(len(my_list) - 1):
    min_index = start_index
    for items in range(start_index + 1, len(my_list)):
        if my_list[items] < my_list[min_index]:
            min_index = items
    temp = my_list[start_index]
    my_list[start_index] = my_list[min_index]
    my_list[min_index] = temp

print("Sorted list:", my_list)