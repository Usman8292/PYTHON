#WAP to print fibbonacci sequence 

num = int(input("Enter a number: "))

def fibonacci(n):
     if n == 0:
         return 0
     elif n == 1:
         return 1
     else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci sequence:")
for i in range(num):
    print(fibonacci(i), end=" ")

#a="\033[4m Hello \033]4m"
#print(a)





    
   