# WAP ro find HCF

'''def compute_hcf(x, y):
    if x>y:
        smaller = y
    else:
        smaller = x
        
    for i in range(1, smaller+1):
        if(x%i==0) and (y%i==0):
            hcf = i
            
    return hcf
num1 = int(input("Enter the number:"))
num2 = int(input("Enter the number:"))

print("the HCF is", compute_hcf(num1, num2))'''


num1 = int(input("Enter the number:"))
num2 = int(input("Enter the number:"))

if num2>num1:
    min = num1
else:
    min = num2
    
    
for i in range(1, min+1):
        
  if(num1%i==0) and (num2%i==0):
    hcf=i
            
print(f"the hcf of these two number is {hcf}")            
        
     
       