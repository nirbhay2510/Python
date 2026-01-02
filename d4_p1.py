import numpy as np    #numpy helps to use array in python instead of list as array is faster tha list (continous memory location)

a=np.array(45)
b=np.array([1,2,3,4])
c=np.array([[1,2,3],[4,5,6]])
d=np.array([[[1,2,3],[3,4,5]],[[6,7,8],[9,8,7]]])

print(a, a.ndim)
print(b, b.ndim)
print(c, c.ndim)                     #ndim-> returns the dimension of array
print(d, d.ndim)


print(b[2])
print(c[1,2])
print(d[0,0,1])                      #accessing elements from array

print(b[1:4:2])                      #array slicing