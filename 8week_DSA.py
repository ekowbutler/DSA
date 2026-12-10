# import numpy as np 

# arr = np.array([4,2,6,1,3,9,5,8])

# print (arr)

# mid = len(arr)//2
# print(mid)

def merge_tow_arrays(a,b):
    
    len_a = len(a)
    len_b = len(b)
    i=j=0
    sort_arr = []
    
    
    while a[i] > len(a) and b[j] > len(b):
        if a[i] > len_b[j]:
            sort_arr.append(a[i])
            a[i] += 1
        else:
            sort_arr.append(b[j])
            b[j] =+ 1
    
    return sort_arr
    
if __name__ =='__main__' :
    
    a = [4,2,6,1]
    b = [3,9,5,8]
print(merge_tow_arrays(a,b))