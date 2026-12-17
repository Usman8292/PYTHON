# # slicing array--slicing in python  means taking
# # elements from one given index to another index.
# # [start:end], [start,end ,step]
# # now we will slice an element from 1 to s
# import numpy as np 
# usman=np.array([1,2,3,4,5,6,7,8,9])
# print(usman[1:5])



# # now we will slice from index for to the end value
# import numpy as np
# usman=np.array([1,2,3,4,5,6,7,8,9])
# print(usman[4:])


# # now we slice the element from the beginning to index
# import numpy as np
# usman=np.array([1,2,3,4,5,6,7,8,9])
# print(usman[:4]) 

# # negative slicing --indexing 3 to end 
# import numpy as np
# usman=np.array([1,2,3,4,5,6,7,8,9])
# print(usman[-6:-4])

# # steps -- you will use step value to determine  the step of the slicing
# # Q-- return every other value from iindex 1 to 5
# import numpy as np
# usman=np.array([1,2,3,4,5,6,7])
# print(usman[1:5:3])#:2 which means cosecutive refuse one by one
# print(usman[1:6:4])


# now return every other number from the entire array
import numpy as np
usman=np.array([1,2,3,4,5,6,7,8,9])
print(usman[::2])
print(usman[::3])


# slicing 2-d array print 7,8,9
import numpy as np
usman=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(usman[1,1:4])
# step first--take idexing
#step2-- we look index which start and end
import numpy as np
usman=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(usman[0:2,2])# put the value from both indexing

#another example--prin`t from both index 1:4
import numpy as np
usman=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(usman[0:2,1:4])
