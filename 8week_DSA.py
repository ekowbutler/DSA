# import numpy as np 

# arr = np.array([4,2,6,1,3,9,5,8])

# print (arr)

# mid = len(arr)//2
# print(mid)

def merge_tow_arrays(a,b):
    sorted_arr = []
    l_pointer = a[0]
    r_pointer = b[0]
    
    while l_pointer < r_pointer:
        sorted_arr.append(l_pointer)
        l_pointer += 1
    sorted_arr.append(r_pointer)
    r_pointer += 1
    
    while r_pointer < l_pointer:
        sorted_arr.append(r_pointer)
        r_pointer += 1
    sorted_arr.append(l_pointer)
    l_pointer += 1
    
    return sorted_arr
    
    # for i in range(len(a)):
    #     print(a[i])
        
    # for i in range(len(b)):
    #     print(b[i])
    
    
    
if __name__ =='__main__' :
    
    a = [4,2,6,1]
    b = [3,9,5,8]
    
    merge_tow_arrays(a,b)