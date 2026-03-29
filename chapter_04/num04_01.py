#real numpy concept  is 
# 1) INSERT, EVERY INSERTION PERFORM THE ORIGINAL ARRAY NOT EFFECT WE MAKE NEW ARRAY THE PERFORM 
# SYNTAX:- np.insert(arrayname,index,value to insert ,axix), axis =0 mtlab row wise shift ,axis=1 mtlab column wise shift 

import numpy as np  # inseet in 1d array 

arr_1= np.array([10,20,30,40,50])

new_arr=np.insert(arr_1,2,60,axis=0) # 60 insert in place of index 2 and perform row wise in 1-d array 

print(new_arr)

# 2) concatenate isme 2 array add hote axis =0 me row ,1 me column

import numpy as np 
arr_1=np.array([10,20,30])
arr_2=np.array([40,50,60])

new_arr=np.concatenate((arr_1,arr_2),axis=0)

print(new_arr) # isme done array add hogya 


# 3) Remove to detete a element of array 

import numpy as np 

arr_1=np.array([10,20,30])


new_arr=np.delete(arr_1,2,axis=0)# to delete  index 2 that is 30 

print(new_arr) # isme  hogya  # O/P [10,20]

#