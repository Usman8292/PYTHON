#Subplots and Layouts Asdjustments
#syntax--subplot(nrows, ncols, index)

# import matplotlib.pyplot as plt

# x = [1,2,3,4]
# y = [10, 20, 15, 25]

# plt.subplot(1,2,1)# mean 1 row and 2 column and 1 subplot
# plt.plot(x,y)
# plt.title('Line Chart')

# plt.subplot(1,2,2)# 1 row , 2 cols, 2 subplot
# plt.bar(x,y)
# plt.title('Bar Chart')

# #plt.tight_layout()
# plt.show()


import matplotlib.pyplot as plt

#fig, ax = plt.splots(nrows, ncols, figsize=(width , height)

fig, ax = plt.subplots(1, 2, figsize= (10, 5))

x = [1,2,3,4]
y = [10, 20, 15, 25]

ax[0].plot(x,y,color='blue')
ax[0].set_title('Line Plot')

ax[1].bar(x,y,color='green')
ax[1].set_title('Bar Chart')
fig.suptitle('comparison of Line and Bar cahrts')
plt.show()

#for use tight_layout
# import matplotlib.pyplot as plt

# fig, ax = plt.splots(nrows, ncols, figsize=(width , height)

# fig, ax = plt.subplots(1, 2, figsize= (10, 5))

# x = [1,2,3,4]
# y = [10, 20, 15, 25]

# ax[0].plot(x,y)
# ax[0].set_title('Line Plot')

# ax[1].bar(x,y)
# ax[1].set_title('Bar Chart')

# plt.tight_layout()
# plt.show()