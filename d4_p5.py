import numpy as np

arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for x in np.nditer(arr):  #use to iterate over each element in array(easier than for loop) 
  print(x)

for idx, x in np.ndenumerate(arr): #use to iterate over each element in array along with its index
  print(idx, x)