import numpy as np
from numpy._core.multiarray import dtype
from numpy._core.numeric import identity
#indexing 
a= np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)
print(a.shape)
#get a specific element
print(a[0,5]) 
#get specific row 
print(a[1,:])
#get specific column
print(a[:,3])
print(a[0,:6:2])
a[1,5]=14
print(a)
#3d example
b=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(b)
print(b[0,1,0])  #3
print(b[0,0,:])  #1,2
print(b[:,0,0])

#initializing diff types of arrays
#all 0s matrix
print(np.zeros((2,3,1))) 

#all 1s matrix
print(np.ones((4,2,3),dtype='int32'))

#any other number
print(np.full((2,2),'m'))
print(np.full_like(a,(1,2,3,2,3,4,5)))

#random decimal numbers
x=np.random.rand(3,3)
print(x)
print(np.random.randint(16,size=(3,3)))
#identity matrix
print(np.identity(3))
arr = np.array([[1,2,3]])
r1 = np.repeat(arr,3,axis=0)
print(r1)

