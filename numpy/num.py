import numpy as np
a = np.array([1, 2, 3], dtype='int16')
b = np.array([[4, 5, 6], [8, 1, 3]])
print(b)
#get dimensions of the array
print(a.ndim)
print(b.ndim)
#get shape of array
print(a.shape)
print(b.shape)
#get the type
print(a.dtype)
print(a.itemsize)
print(a.size*a.itemsize)
#that is equal to nbytes
print(a.nbytes)

