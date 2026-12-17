# write a program of square root
import math 
a=int(input("enter the cofficient"))
b=int(input("enter the cofficient"))
c=int(input("enter the cofficient"))

discriminant=b**2-4*a*c
if discriminant>0:
    root1=(-b+math.sqrt(discriminant))/(2*a)
    root2=(-b-math.sqrt(discriminant))/(2*a)
    
elif discriminant==0:
    root=-b/(2*a)
    print(f"Root: {root}")
    
else:
    real_part=-b/(2*a)
    imaginary_part=math.sqrt(abs(discriminant))/(2*a)
    print(f"Root 1: {real_part}+{imaginary_part}i")
    print(f"Root 2: {real_part}-{imaginary_part}i")   
    