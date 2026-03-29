#THERE ARE SOME NUMPY PROJECT  Date-29-03-2026
# 1.) Student Data Analysis System
# THEY ANALYSIS 
# 1.who scored more , less , average marks , percentage of each student and who toped in class 
 
import numpy as np 

#all student total marks are  given in marks variable
marks=np.array([400,360,522,560,567,490,540])

# 1. WHO SCORED MAX 
print(max(marks)) # 567 
# find order of stduent they have good marks 
order=np.argmax(marks)
print(order) #4 567 placed in index 4 

# 2.WHO SCORED MIN
print(min(marks)) # 360 
#find order of stduent they have LESS marks 
order=np.argmin(marks)
print(order)  # 1 360 placed in index 1

#3. AVERAGE MARKS 
average = np.mean(marks, axis=0)
print(average) # 491.285 average of alll student ,marks 

#4 .PERCENTAGE OF ECAH STUDENT MARKS FULL MARKS 600 
per_list = []
for num in marks :
 per_cent=(num/600)*100
 print(per_cent)
 # o/p [60,87,93.3,94.5,82.6,90]

 # topper of class who there percentage is greater than to all

 per_list.append(per_cent)
 print(per_list)

 #5.find topper in class
#print(max(per_list)) #94.5 
max=per_list[0]
for top in per_list:
    if max<top:
       max=top
print(max) 
