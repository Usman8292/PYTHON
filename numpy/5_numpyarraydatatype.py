# Data types in python: string,integer,float,boolean,complex
#data type in numpy: 
# i for interger
#b for boolean or bool
#u for unsigned integer
#f for float
#c for complex float
#m for timedelta
#M for datetime
# o for object
#S for string
#U for unicode string
#V-memory

#checking the data type of numpy array -- dtype
import numpy as np
usman=np.array([1,2,3,4])
print(usman.dtype) 

#checking the datatype of numpy array --string
import numpy as np
usman=np.array(["apple","banana","cherry"])
print(usman.dtype)


# #createing arry with a defned data type: 
import numpy as np
usman=np.array([1,3,4,5],dtype='S')
print(usman)
print(usman.dtype)

# now we will create an array with datatype of 4 byte array

import numpy as np
usman=np.array([1,3,4,5],dtype='i4')
print(usman)
print(usman.dtype)

# if a type is given which the element cannot be casted 
#then numpy wioo raise error . what if a value cannot be converted
'''import numpy as np
usman=np.array(['a','2','3'], dtype='i')
print(usman)
print(usman.dtype)'''''

# if converting data type in existing array --astype()
import numpy as np
usman=np.array([1.1, 2.3, 4.4])
usman1=usman.astype('i')#or we can write int=i
print(usman1)
print(usman1.dtype) 

#converting datatype from integer from boolean
import numpy as np
usman=np.array([0,1,3])
usman1=usman.astype(bool)
print(usman1)
print(usman1.dtype)  


