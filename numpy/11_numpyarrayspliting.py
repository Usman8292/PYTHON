#splitting arrays is numpy--it reverse to joining, breaking the array
# array_split
# split the array in three part

import numpy as np
usman=np.array([1,2,3,4,5,6])
usmannew=np.array_split(usman,3)
print(usmannew)

#split in four part
import numpy as np
usman=np.array([1,2,3,4,5,6])
usmannew=np.array_split(usman,4)
# usmannew1=np.array_split(usman,1)
print(usmannew)
# print(usmannew1)

#split into array with index
import numpy as np
usman=np.array([1,2,3,4,5,6])
usmannew=np.array_split(usman,3)
print(usmannew)
print(usmannew[0])
print(usmannew[1])
print(usmannew[2])

# splitting the 2--D array
import numpy as np
usman=np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12]])
usmannew=np.array_split(usman,3)
print(usmannew)


# split the 2--D array into three 2--D parts
import numpy as np
usman=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
usmannew=np.array_split(usman,3)
print(usmannew)

# splitting the 2--D into three 2--D along with rows
import numpy as np
usman=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
usmannew=np.array_split(usman,3,axis=1)
print(usmannew)

# split in column
import numpy as np
usman=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
usmannew=np.hsplit(usman,3)
print(usmannew)
