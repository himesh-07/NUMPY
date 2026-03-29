#VECTORIZATION 
# IT IS USED TO DO MATHEMATICAL OPERATION WITHOUT USING LOOP 
# 1.ADDITION 
import numpy as np

int_a1= np.array([10,20,30,])
int_a2 =np.array([40,50,60])

res= int_a1 + int_a2
print(res) #o/p is [50,70,90] they show each elment preform each operation 

#2. MULTIPLICATION 
import numpy as np 

new_1=np.array([12,30,30,40])
new_2=new_1*2
print(new_2) # O/P IS [24,60,60,80]


# DIFFERENCE BTN BOARDCASTING VS VECTORIZATION 
# BOTH ARE MORE FASTER THAN LOOP 