#insert elemnt in 2d array append 
import numpy as np 

arr_1= np.array([[1,2],[3,4]])

new_array= np.insert(arr_1,-2,[5,6],axis=0)

print(new_array)

# 1.)append to add elemnt in array 
import numpy as np 

arr_1=np.array([10,20,30])

new_arr = np.append(arr_1,[40,50,60])
print(new_arr) # OUTPUT IS [10,20,30,40,50,60]


# 2.) stacking we use vstack and hstck for vertically (row) , for  horizontally (coloumn)

import numpy as np 

arr_1=np.array([[10,20]])
arr_2=np.array([[30,40]])
print(np.vstack((arr_1,arr_2))) # o/p  is [[10 20]
                                          #[30 40]]
print(np.hstack((arr_1,arr_2)))# o/p is [[10 20 30 40]] horizontal insert hua 


# 3.) split is used to make subarray of Splitting breaks one array into multiple.
# we use vsplit and hspilt both are followed 
import numpy as np 

arr_1=np.array([10,20,30,40,70,50])

print(np.split(arr_1,2))
#o/p is [array([10, 20, 30]), array([40, 70, 50])]