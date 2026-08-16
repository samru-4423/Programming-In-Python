import numpy as np;

arr1 = np.array([10,20,30,40,50,60])
arr2 = np.array([10,20,35,40,55,60])

position = np.where(arr1==arr2)

print("Match positions: ", position)