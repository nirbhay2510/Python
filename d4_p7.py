import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

x = np.where(arr%2 == 0) #returns index where condition is satisfied

print(x)

b=np.array([3,2,16,3,72,21,20,1])
print(np.sort(b))