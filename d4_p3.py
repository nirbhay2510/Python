import numpy as np

arr=np.array([1,2,3,4,5,6,7,8,9])

b=arr.copy()  #data change in original array does not affect this array
c=arr.view()  #data change in original affects in this array also

print("before change: ",arr)
arr[1]=46
print("after change: ",arr)
print(b)
print(c)
