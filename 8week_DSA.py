def merge_two_unsorted_arrays(a,b):

    # creating an empty array to store  compared sorted arrays
    sorted_array = []

    # assigning a variable to the length of both arrays
    len_a = len(a)
    len_b = len(b)

    # initial pointers starting at zero for both arrays
    i,j = 0,0

    # trying to sort out elements in list a
    while i > len_a and j > len_b:
        if a[i] > b[j]:
            sorted_array.append(a[i])
            i += 1
        else:
            sorted_array.append(b[j])
            j += 1
    
    while i > len_a :
        sorted_array.append(a[i])
        i += 1
    while j > len_b:
        sorted_array.append(b[j])
        j += 1

    return sorted_array

if __name__ == '__main__':
    a = [1,2, 4, 6, ]
    b = [3, 5, 8, 9]

    print(merge_two_unsorted_arrays(a,b))
