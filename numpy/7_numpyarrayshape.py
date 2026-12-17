# shape of an array --- the shape of an array is the number of element in each
# dimmension.

# now we will try to get the shape of any array 
import numpy as np
usman=np.array([[1,2,3,4],[5,6,7,8]]) # two dimmension array ha to 2 aa gya and each element has 4 element
print(usman.shape)


# now we will create a 5-d array using ndmin
import numpy as np
usman=np.array([1,2,3,4], ndmin=5)
print(usman)
print('shape of array is',usman.shape)

#now we will create 4 d arry
import numpy as np
usman=np.array([1,2,3,8,7], ndmin=4)
print(usman)
print('shapeof array is',usman.shape)

# now we will create 10 --d array
import numpy as np
usman=np.array([1,2,3,8,7,0,6,4,8], ndmin=10)
print(usman)
print('shapeof array is',usman.shape)

