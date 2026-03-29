# CHAPTER -3 INDEXING AND SLICING
# INDEX mtlab array start hota hai 0 indes se aur size hamesa n-1 tak chalta hai
# arr[0]mtlab array ka first element 
# arr [1]mtlab array ka second element 
# arr[postive ]hai to left to right 
# arr[negetaive] hai to  right  to left 
# slice hota hai extect set of data 
# jisme subarray ko extract kar skte hai 
# SYNTAX array[start:stop:step] step by default 1 hota hai,Step = kitne gap (jump) se elements uthana hai
import numpy as np 

num1=np.array([10,20,30,40,50])
print(num1[1:5])# START \FORM INDEX 1 TO 4
print(num1[0:1])#START FROM INDEX 0 TO 0 MTLAB \FIRST ELEMT 
print(num1[0:-1])# START FROM O FROM LEFT AND -1 FROM RIGHT 
print(num1[::-4])#Reverse direction (kyunki step negative hai)Har 4th element uthao
#Ab step 4: reverse arr[50,40,30,20,10]
#👉 index 0 → 50
#👉 index 4 → 10

print(num1[::4])# ISME reverse nahi hua start from index 0 and end with index for
print(num1[:5:4])#Start from index 0, then jump 4:

#index 0 → 10
#ndex 4 → 50
print(num1[:5:])