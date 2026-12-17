# filtering: Getting some elements out of an existing array and creating an new array is called iltering
# a bollean index list is a list boolean corresponding to indexes(true, false)

# create an array from the element on index 0 to 2
import  numpy as np
usman=np.array([45,56,73,23])
usman1=[True,False,True,False]
usman2=usman[usman1]
print(usman2)


#now we will create filter rray :that will return value higher than 45
import numpy as np
usman=np.array([45,56,73,23])
emptyusman=[]
for element in usman:
    if element>45:
        emptyusman.append(True)
    else:
        emptyusman.append(False)
usmannew=usman[emptyusman]
print(emptyusman)
print(usmannew)

# create a filter array that return only even elements from the original array
import numpy as np
usman=np.array([1,2,3,4,5,6,7])
usmanempty=[]
for i in usman:
    if i%2==0:
        usmanempty.append(True)
    else:
        usmanempty.append(False)
usmannew=usman[usmanempty]
print(usmanempty)
print(usmannew)


#next alternate method and directly doing filter array
import numpy as np
usman=np.array([41,42,43,44])
usmanempty=usman>42
usmannew=usman[usmanempty]
print(usmanempty)
print(usmannew)                