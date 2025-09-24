import numpy as np
my_arrayA=np.array([10,20,30,40,50])
my_arrayB=np.array([5,4,3,2,1])
print(my_arrayA+my_arrayB)
print(my_arrayA*my_arrayB)
print(my_arrayA /my_arrayB)
print(my_arrayA-my_arrayB)
print(my_arrayA.max())
print(my_arrayA.min())
my_arrayA=np.array([10,20,30,40,50])
reshaped_array=my_arrayA.reshape(5,1)
print(reshaped_array)
print('Dot product of A and B',np.array)

import pandas as alias_pd
students_data=({'name':'alice',"age":20,'grade':'A','marks':85},
               {'name':'bob','age':22,'grade':'B','marks':78},
               {'name':'charlie','age':19,'grade':'A','marks':92},
               {'name':'david','age':21,'grade':'c','marks':65},
               {'name':'eva','age':20,'grade':'B','marks':74})
df = alias_pd.DataFrame(students_data)
print(df)