# Matplotlib(pyplot)-- seaborn is a library that uses matplotlib underneth to plot graph i, r pyplot.
#Distplot-- distribution plot(curve plot--histrogram) 
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot([0,1,2,3,4,5])
plt.show()

# ploting a distplot without the histrogram
import matplotlib.pyplot as plt
import seaborn as sns
x=([0,1,2,3,4,5])
sns.distplot(x,hist=False)
plt.show()
