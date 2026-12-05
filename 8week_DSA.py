def insertion_sort(list_a):
    for i in range(1, len(list_a)):
        value_to_sort = list_a[i]
        while i > 0 and list_a[i - 1] > value_to_sort:
            list_a[i], list_a[i - 1] = list_a[i - 1], list_a[i]
            i -= 1
    return list_a


arr = [7, 3, 6, 1, 9, 2, 5]
print(insertion_sort(arr))
