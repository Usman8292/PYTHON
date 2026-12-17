# reshaping-- means changing the shape of an array , like adding or removing the elements 


# reshaping from 1-d to 2-d
import numpy as np
usman=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
usman1=usman.reshape(4,3)# means total elements 12 and divide in 4 parts and each part has 3 elements 
print(usman1)

# reshaping from 1--d to 3--d
import numpy as np
usman=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
usman1=usman.reshape(2,3,2) # first 2 means divede in two parts and 3 means each part break 3 parts whis has 2 elements
print(usman1)

#1-d to 2-d
import numpy as np 
usman=np.array([1,2,3,4,5,6,7,8])
usman1=usman.reshape(2,4)
print(usman1)

# return copy or view
import numpy as np 
usman=np.array([1,2,3,4,5,6,7,8])
print(usman.reshape(2,4).base)

#unkown dimension pass-- -1
import numpy as np 
usman=np.array([1,2,3,4,5,6,7,8])
usman1=usman.reshape(2,2,-1)# convert 2-d array and break each elements in 2 parts and -1 means 2 elements
#and unknown elements
print(usman1)

# flattening the array by converting multidimension array in 1-d
import numpy as np
usman=np.array([[1,2,3],[4,5,6]])
usman1=usman.reshape(-1)
print(usman1)

# there are many functions for changing the shape of an array in numpy like flattern, ravel and also rearranging 
# the elements rot90, flip,fliplr,flipud the all are actually comes are advance numpy