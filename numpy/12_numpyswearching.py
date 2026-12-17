# searching array: you can search an array for a certain vaslue and return the indexes that get the match byusing where()
import numpy as np
usman=np.array([1,2,3,5,4,4])
usmannew=np.where(usman==4)
print(usmannew)
print(type)


# now we will find the indexes where the values are even:
import numpy as np
usman=np.array([1,2,3,4,5,6,7,8])
usman1=np.where(usman%2==0)# answer will give in form of indexing
print(usman1)

# for odd-----
import numpy as np
usman=np.array([1,2,3,4,5,6,7,8])
usman1=np.where(usman%2!=0)# answer will give in form of indexing
print(usman1)



# searchsorted()--perform binary search in array:
#now we wil find the index where the value is 7 should be inserted
import numpy as np
usman=np.array([6,7,8,9])
usman1=np.searchsorted(usman,7)
print(usman1)

# now we will search from right side
import numpy as np
usman=np.array([6,7,8,9])
usman1=np.searchsorted(usman,7,side='right side')
print(usman1)


# how to search mutiple values:
import numpy as np
usman=np.array([1,3,5,7])
usman1=np.searchsorted(usman,[2,4,6])
print(usman1)
