# data distribution is a list of all possib;e value and how often each value occor
# such list areimportant when working with staticts and data science

# Random distribution : probability function
#now we will generate 1-D aray with 100 value where each value has to be 3,5,7,9,
# probability for the value 3 is set to be 0.1
# probability for the value 5 is set to be 0.3
# probability for the value 7 is set to be 0.6
# probability for the value 9 is set to be 0
# the sum of all probability number should be "1"

from numpy import random
usman=random.choice([3,5,7,9], p=[0.1, 0.3, 0.6, 0.0], size=(100))
print(usman)

# 2--d with 3 rows each contining three values
from numpy import random
usman=random.choice([3,5,7,9], p=[0.1, 0.3, 0.6, 0.0], size=(3,5))
print(usman)