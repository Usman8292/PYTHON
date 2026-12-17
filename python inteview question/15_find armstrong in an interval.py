# WAP to print armstrong number in an interval
lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limt: "))

for n in range(lower, upper+1):
    order = len(str(n))
    copy_n = n
    sum = 0
    while(n>0):
        digit = n%10
        sum += digit**order
        n = n//10
    if(sum==copy_n):
        print(f"{copy_n} is Armstrong number")
    else:
        print(f"{copy_n} is not Armstrong number")        
