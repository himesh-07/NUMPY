# CHAPTER 2 IS "ARRAY PROPERTIES AND OPERATIONS "
# THEY ARE CONSIDER MAINLY 5 PARTS
# 1, shape IS FOR FIND DIMESION OF ARRAY(2D, OR 3D ), AND FOR ROW AND COLOUMN , 
# 2, size IS FOR FIND NO OF ELEMENT IN ARRAY 
# 3. ndim IS FIND TYPE OF DIMESION (1D, 2D ,3D)
# 4 . dtype is for find data type for elemrnt 
# 5. astype is for convert one date type to another data type 
# AGGERATION FUNCTION 
  #  1. shape 
import numpy as np 

arr_2d = np.array([[1,2,3],
                [4,5,6]])

print(arr_2d.shape)

# output (2,3)



  # 2.size
import numpy as np 

arr_2d= np.array([[1,2,3],[4,5,6],[7,8,9]])

print(arr_2d.size)
  # output 9 


  # 3.ndim
import numpy as np 

arr_2d =np.array([[1,2,],[3,4],[5,6]])
arr_3d = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(arr_2d.ndim)
print(arr_3d.ndim)
 
  # output  2 -> 2d array , 3-> 3d array

   # 4.dtype
import numpy as np 

arr_1=np.array([1,2,3,4])
arr_2=np.array([2.3,4.6,5])

print(arr_1.dtype)
print(arr_2.dtype)
#OUTPUT INT , float 
  
  # 5.astype 
import numpy as np 

arr_1=np.array([1.3,2.3,4,5])# lfoat
arr_2= arr_1.astype(int)

print(arr_2)
# output [1 2 3 4 5]
print(arr_2.dtype)
 #output int64

 #6.AGGRESSION FUNCTION 
import numpy as np 

arr_1=np.array([10,20,30,40,50,60])

print(np.sum(arr_1))
print(np.min(arr_1))
print(np.max(arr_1))
print(np.std(arr_1))
print(np.var(arr_1))
#output 210
10
60
17.07825127659933
291.6666666666667# 