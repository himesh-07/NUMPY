# in this chapter discuss on BROADCASTING AND VECTORIZATION 
#Broadcasting in NumPy allows us to perform arithmetic operations on arrays of different shapes without reshaping them.
#  It automatically adjusts the smaller array to match the larger array's shape by replicating its values along the necessary dimensions. 
# This makes element-wise operations more efficient by reducing memory usage and eliminating the need for loops.

#EXAMPLE 1. Broadcasting a Scalar to a 1D Array
import numpy as np 

arr_1= np.array([10,20,30])
res = arr_1+1
print(res) # O/P [11,21,31]

#EXAMPLE 2 .Broadcasting a 1D Array to a 2D Array
import numpy as np

a = np.array([2, 4, 6])
b = np.array([[1, 3, 5], [7, 9, 11]])
res = a + b
print(res) #O/P [[ 3  7 11]
                #[ 9 13 17]]
        