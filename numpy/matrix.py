import numpy as np
'''output = np.ones((5,5))
z= np.zeros((3,3))
z[1,1]=9
print(z)

output[1:4,1:4]=z
print(output)

a =np.array([1,2,3])
b= a.copy()
b[0]=100

print(b)
print(a)
'''
#mathematics
a=np.array([1,2,3,4])
print(a+2)
print(a)
print(np.sin(a))
print(np.cos(a))

#linear algebra
a=np.ones((2,3))
b=np.full((3,2),2)
print(np.matmul(a,b))

#printing determinant
c= np.identity(3)
print(np.linalg.det(c)) 

#statistics

stats=np.array([[1,2,3],[4,5,6]])
print(stats)
print(np.min(stats))
