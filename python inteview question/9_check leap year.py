#Write the progrem to check a leap year

# year=int(input("Enter a year:"))
# if(year%400==0) or  ((year%100!=0) and (year%4==0)):
#     print("is leap year")

# else:
#     print("not leap year")   


year = int(input("enter the year:"))
if (year % 400 == 0 ) and (year % 100 == 0):
    print(f"{year}, is a leap year")
    
elif(year % 4 == 0) and (year % 100 !=0):
    print(f"{year}, is a leap year")

else:
    print("Not a leap year")    
    