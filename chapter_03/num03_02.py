import numpy as np #filter array 

arr_1= np.array([40,41,42,43,44])

new_array=[] #create new empty list 

for num in arr_1: #go through each element in arr
    if num < 45:
        new_array.append(True)
    else:
        new_array.append(False)

newarr = arr_1[new_array]
print(new_array)
print(newarr)