# normal(Gaussian) disrtibution 
# random.normal()  method -loc,scale,size
from numpy import random
usman=random.normal(size=(2,3))
print(usman)

# here we will generate a random normal  dist of size 2*3 with mean(loc) at 1 and standard dviation(scale)2
from numpy import random
usman=random.normal(loc=1,size=(2,3))
print(usman)

# visualisatioin of normal distribution
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 
sns.distplot(random.normal(size=1000),hist=False)
plt.show()