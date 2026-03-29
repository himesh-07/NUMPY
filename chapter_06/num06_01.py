#In chapter 6 tell about HANDLING MISSING AND SPECIAL VALUES 
# IN numpy they provide 3 build in functio 
#1.np.isnan ->nan mtlab non to num ,isme check karta hai ki value NaN (Not a Number) hai ya nahi hai to true nahi to false
#Missing data detect karne me
#Data cleaning me ,Machine Learning preprocessing me
# 1. np.isnan 
import numpy as np

arr_1=np.array([10,20,np.nan,40,np.nan])

print(np.isnan(arr_1)) #o/p [False False  True False  True]

# 2.nan_to_num()
# ISME AHAR NAN HAI TO NUMBER REPLACE KAR SKATE HAI 
import numpy as np 

arr_2=np.array([10,20,np.nan,40,np.nan])
new_arr=np.nan_to_num(arr_2)
print(new_arr) #nan par 0 se replace hua np.nan_to_num missing value deafault me 0 hota hai 

#3.isinf() isme  to Check karta hai ki value Infinity (∞ ya -∞) hai ya nahi
#HUA A TRUE HOGA YE BATAO HAI KI ARRAY ME - YA + HAI KI NAHI 
import numpy as np 

arr_1=np.array([10,20,np.inf,40,-np.inf])

print(np.isinf(arr_1)) #0/P [False False  True False  True] HAI WAHA PE TRUE 
#ab isko replace karna hai to 
#USE NAN_TO _NUM
new_arr=np.nan_to_num(arr_1,posinf=1000,neginf=-1000)
print(new_arr) #o/p is [   10.    20.  1000.    40. -1000.] # ye hohgya jaha par - np.inf hai waha negetive aya aur jaha + hai waha positive aya 