# #write a python program to convert kilometer to miles
kilometer=float(input("Enter the distance in kilometer:"))
conversion_factor=0.6213271

miles=float(input("Enter the distance in miles:"))
miles=kilometer*conversion_factor

print(f"{kilometer} kilometer is equal to {miles} miles")

