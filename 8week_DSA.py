# def merge_two_sorts(arr):
#     if len (arr) <= 1:
#         return arr
#     mid = len(arr)//2

#     left = arr[:mid]
#     right = arr[mid:]

#     left = merge_two_sorts(left)
#     right = merge_two_sorts(right)

#     return merge_two_unsorted_arrays(left,right)


# def merge_two_unsorted_arrays(a,b):

#     # creating an empty array to store  compared sorted arrays
#     sorted_array = []

#     # assigning a variable to the length of both arrays
#     len_a = len(a)
#     len_b = len(b)

#     # initial pointers starting at zero for both arrays
#     i,j = 0,0

#     # trying to sort out elements in list a
#     while i < len_a and j < len_b:
#         if a[i] < b[j]:
#             sorted_array.append(a[i])
#             i += 1
#         else:
#             sorted_array.append(b[j])
#             j += 1

#     while i < len_a :
#         sorted_array.append(a[i])
#         i += 1
#     while j < len_b:
#         sorted_array.append(b[j])
#         j += 1

#     return sorted_array

# if __name__ == '__main__':
#     #arr = [3, 5, 8, 9,1,2, 4, 6, ]
#     arr = [20,3, 5, 8, 9,1,6,2,4]
#     merger = merge_two_sorts(arr)
#     print(merger)


import numpy as np 
import pandas as pd
from numpy.random import randn

n= np.array([1,2,3,4,"toy"])

print (n)

a = [1, 2, 3, 4, "toy"]
print(a) 


np.random.seed(101)
df = pd.DataFrame(randn(5, 4), ["A", "B", "C", "D", "E"], ["W", "X", "Y", "Z"])
print (df)