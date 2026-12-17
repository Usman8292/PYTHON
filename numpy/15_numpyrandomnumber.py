# random meaning: something that cannot be predicated  logically
#now we will generte a random number fom 0 to 100
import numpy as np# written and cannot  be written
from numpy import random
usman=random.randint(100)
print(usman)


# and you can also generate float() via rand() from 0 to 1
from numpy import random
usman=random.rand()
print(usman)


# you can also generate random array.
# we will genarte 1--D contaning 5 Random int from 0 to 100 
from numpy import random
usman=random.randint(100, size=(5))
print(usman)

# you caan also genaerate 2D array with 3 rows,each row containing 5 random int from 0 to 100
from numpy import random
usman=random.randint(100, size=(3,5))
print(usman)

#we will generate float
from numpy import random
usman=random.rand(3)
print(usman)

# we will generate 2D
from numpy import random
usman=random.rand(3,5)
print(usman)


# you an also generate random number from an array
# choice()
from numpy import random
usman=random.choice([3,5,6,8,9], size=(3,5))
print(usman)

