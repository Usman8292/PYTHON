# Saving figures(Simple Beginner Guide)
#syntax--savefig('filename.extension', dpi=value, bbox_inches='tight')
import matplotlib.pyplot as plt


x = [1,2,3,4]
y = [10,20,15,25]


#create plt
plt.plot(x,y, color='blue', marker='o')
plt.title('Simple Line Plot')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')


plt.savefig('line_plot', dpi=100, bbox_inches='tight')
plt.show()