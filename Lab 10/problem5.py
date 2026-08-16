import numpy as np;

arr = np.array([1,-2,3,4,-5,6,-7,8,9,-10])

print("Original Array:", arr)

arr[arr<0] = 0

print("After replacing negative value with zero: ", arr)