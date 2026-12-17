# Write a python program of swap  two number

a=input("Enter value the first number(a):")
b=input("Enter the second number(b):")

# print(f"original values a={a}, b={b}")
# without f string 
print("swapped value a=",a, "b=",b)
temp=a
a=b
b=temp
print(f"swapped value: a={a}, b={b}")

# OR
# a = 45
# b = 23

# temp = a
# a = b
# b = temp
# print("a=",  a)
# print("b=",  b)