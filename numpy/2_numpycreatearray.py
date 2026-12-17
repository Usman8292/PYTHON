#we will create a numpy ndarrayobject
#the array object in numpy is called ndarray
#array()
import numpy as np
x=np.array([1,3,5,6,7])
print(x)
print(type(x))

#we can also pass a list, tuple or any array like object with array ().and it will be converted to ndarray
import numpy as np 
y=np.array((1,3,5,6,7)) 
print(x)
print(type(x))

#dimension in arrays(nested arrays)
#now ve will create o-d array
import numpy as np
x=np.array(42)
print(x)

#now we create 1-D array
import numpy as np
x=np.array([1,3,5,7])
print(x)
#create a 2-D array?
import numpy as np
x=np.array([[1,2,3,4],[4,5,6,7]])
print(x)


#now ve will create 3-array with 2Darray?
import numpy as np
x=np.array([[[1,2,3,4],[4,5,6,7],[3,4,5,6]]])
print(x)

#check how many dimensions in the array : ndim attribute
import numpy as np
a=np.array(42)
b=np.array([1,2,3,4,5])
c=np.array([[1,2,3,4],[4,5,6,7]])
d=np.array([[[1,2,3,4],[4,5,6,7],[3,4,5,6]]])
print(a.ndim)
print(b.ndim)
print(c.ndim) 
print(d.ndim)

#craete an array with 5 dimmensions and verify that it has 5 dimmension
import numpy as np
sharad=np.array([1,2,3,4,5], ndmin=5)
print(sharad)
print('no of dimensions:', sharad.ndim) 


