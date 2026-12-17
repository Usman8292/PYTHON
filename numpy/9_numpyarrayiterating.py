# iterating array--means going through the elements one by one or step by step
#like for loop 

# iterate the elements 1-d
import numpy as np 
usman=np.array([1,2,3])
for i in usman:
    print(i)
    
# iterate in 2--d
import numpy as np 
usman=np.array([[1,2,3],[4,5,6]])
for i in usman:
    print(i)
    
# iterate on each elements of the 2-d
import numpy as np 
usman=np.array([[1,2,3],[4,5,6]])
for i in usman:
    for a in i:
        print(a)
        
        
# iterate 3--d
import numpy as np 
usman=np.array([[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]])
for i in usman:
    for a in i:
        for b in a:
            print(b)
            

# iterating arrays using the nditer() function
# now we will iterate on each scalar elements
import numpy as np
usman=np.array([[[1,2],[3,4],[5,6],[7,8]]])
for i in np.nditer(usman):
    print(i)
    
# now we will iterate with different step size
import numpy as np
usman=np.array([[1,2,3,4],[5,6,7,8]])
for i in np.nditer(usman[:, ::2]):
    print(i)    