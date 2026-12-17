#plt.plot(x,y, color= 'color name'  linestyle='line_style' linewidth=value, marker='marker symbol' , label='label name')
#1--plt.plot

import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.show()


#2--plt.title

import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.title('Monthly sales data report')
plt.show()

#3--plt.legend
import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.title('Monthly sales data report')
plt.legend(loc='lower right')# and we can use upper left
plt.show()

#4--plt.grid
import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.title('Monthly sales data report')
plt.legend(loc='lower right')
plt.grid(color='gray', linestyle=':', linewidth=1)# grid means -- line style of row and column
plt.show()

#5--axis limit(plt.xlim,plt.ylim)
import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.title('Monthly sales data report')
plt.legend(loc='lower right')
plt.grid(color='gray', linestyle=':', linewidth=1)
plt.xlim(1,4)
plt.ylim(0,2000)
plt.show()

#6---Axis ticks(plt.xticks,plt.yticks)
import matplotlib.pyplot as plt

Months = [1,2,3,4]
Sales = [1000,1500,1200,1800]

plt.plot(Months, Sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.title('Monthly sales data report')
plt.legend(loc='lower right')
plt.grid(color='gray', linestyle=':', linewidth=1)
plt.xlim(1,4)
plt.ylim(0,2000)
plt.xticks([1,2,3,4], ['M1', 'M2', 'M3', 'M4'])
plt.show()


#7--plt.show (without this  our graph not show )



