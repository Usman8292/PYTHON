# permutatipn refers to an arrangement of elements lke [3,2,1] is permutation of [1,2,3] and vice versa
# the numpy random module provide 2 methods : shufle() and permutation()

# now we will randomly suffle elements for he below array
from numpy import random
import numpy as np
usman=np.array([1,2,3,4,5])
random.shuffle(usman)# shuffle method make changes to the original array
print(usman)

# now we will generate permutation of elements for the below array.
from numpy import random
import numpy as np
usman=np.array([1,2,3,4,5])
#random.permutation(usman)
print(random.permutation(usman))