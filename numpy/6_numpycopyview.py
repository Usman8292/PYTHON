# difference between numpy array copy and view
#we will make a copy change in original array ,and display both

import numpy as np
usman=np.array([1,2,3,4,5])
usman1=usman.copy()
usman1[0]=42
print(usman)
print(usman1) 

# now we will make a view , change original display both

import numpy as np
usman=np.array([1,2,3,4,5])
usman1=usman.view()
usman[0]=42
print(usman)
print(usman1)
