# chapter--3--plotting Bar charts, pie charts, and histograms
# plt.bar, height, color='color  name', width=value, label='label name'
import matplotlib.pyplot as plt

product = ['A', 'B', 'C', 'D']
sales=[1000, 1500, 800, 1200]

plt.bar(product, sales, color='orange', label='sales.2025')#if I write in front of bar (barh) then result is horizontal
plt.xlabel('product')
plt.ylabel('sales')
plt.title('product sales comparision')
plt.legend(loc='upper right')
plt.show()


#plotting pie charts--pie charts doing our data repersenting as slices of circle(plt.pie---we can pass labels=labels_list, color=colors_list autopct='%1.1f%%'(how many percentage come all slices)
import matplotlib.pyplot as plt

regions=['North', 'South', 'East', 'west']
revenue=[3000, 2000, 1500, 1000]# revenue means -- total income or earning from sales

plt.pie(revenue, labels=regions, autopct="%1.1f%%", colors=['gold', 'skyblue', 'lightgreen', 'coral'])# autopct means -- it tells to write the percentage value on each slice of the pie chart -- for example --(3000/8000)*100(percentage)
plt.title('Revenue Contibution By Region')
plt.show()

# #plt.hist(data, bins=number_of_bins, color='color name', edgecolor='black'
import matplotlib.pyplot as plt

scores = [45, 67, 89, 56, 78, 88, 92, 60, 74, 81, 59, 66, 75, 82, 90, 85, 70, 73, 68, 77]
plt.hist(scores, bins=5, color='purple', edgecolor='black')
plt.xlabel('Score Range')
plt.ylabel('Number of Students') 
plt.title('score distribution of scores')
plt.show()