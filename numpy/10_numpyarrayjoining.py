# joining the numpy arry--here we will pass concatenate()-means join
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.concatenate([(usman,usman1)])
print(usman2)

# joining of 2-D arrays along with rows (axis--1)
import numpy as  np
usman=np.array([[1,2],[3,4]])
usman1=np.array([[5,6],[7,8]])
usman2=np.concatenate((usman,usman1),axis=1)
print(usman2)

# joiining array using the stack function
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.stack((usman,usman1),axis=1)
print(usman2)

# stacking along with rows: hstack()
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.hstack([(usman,usman1)])
print(usman2)

# stacking along with column
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.vstack([(usman,usman1)])
print(usman2)

# stacking along with hight(depth)
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.dstack([(usman,usman1)])
print(usman2)

# together all output
import numpy as np
usman=np.array([1,2,3])
usman1=np.array([4,5,6])
usman2=np.hstack([(usman,usman1)])
usman4=np.concatenate([(usman,usman1)])
usman5=np.stack([(usman,usman1)])
usman6=np.vstack([(usman,usman1)])
print(usman2)
print(usman4)
print(usman5)
print(usman6)


