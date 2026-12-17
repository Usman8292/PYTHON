#Array indexing is the same as accessing an array element.start with zero, second 1
import numpy as np 
sharad =np.array ([1,2,3,4])
print(sharad[2])

# we can get the third element 
import numpy as np
sharad = np.array([1,2,3,4])
print(sharad[2]+sharad[3]) 

# accessing the 2-D it is like a row and column
import numpy as np
king=np.array([[1,2,3,4,5],
               [6,7,8,9,10]])
print('second element in the first row', king[0][1])
print("5th element in the second row",king[1,4]) 

# accesing the 3-d
import numpy as np
usman=np.array([[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]])
print(usman[0,2,1])
