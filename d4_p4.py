import numpy as np

a=np.array([1,2,3,4,5,6,7,8,9])
b=a.reshape(3,3)  #convert 1D array to higher dimension array

c=np.array([[9,8,7],[4,3,2]])
d=c.reshape(-1)  #convert higher dimension array to 1D array

print(a,"\n")
print(b,"\n")
print(c,"\n")
print(d,"\n")