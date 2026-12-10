# import numpy as np 

# arr = np.array([4,2,6,1,3,9,5,8])

# print (arr)

# mid = len(arr)//2
# print(mid)

def merge_tow_arrays(a,b):
    
    sort_arr = []
    len_a = len(a)
    len_b = len(b)
    i=j=0
    
    
    while a[i] < len_a and b[j] < len_b:
        if a[i] < b[j]:
            sort_arr.append(a[i])
            i += 1
        else:
            sort_arr.append(b[j])
            j += 1
    
    
    while a[i] < len_a:
        sort_arr.append(a[i])
        i += 1
    while b[j] < len_b:
        sort_arr.append(b[j])
        j += 1
        
    return sort_arr
    
if __name__ =='__main__' :
    
    a = [4,2,6,1]
    b = [3,9,5,8]
print(merge_tow_arrays(a,b))