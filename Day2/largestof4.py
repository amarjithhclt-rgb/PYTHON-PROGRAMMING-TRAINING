a=input("Enter the value of a: ")
b=input("Enter the value of b: ")
c=input("Enter the value of c: ")
d=input("Enter the value of d: ")

if a>=b and a>=c and a>=d:
    print(f"{a} is the largest")
elif b>=c and b>=d:
    print(f"{b} is the largest")
elif c>=d:
    print(f"{c} is the largest")
else:
    print(f"{d} is the largest")    
