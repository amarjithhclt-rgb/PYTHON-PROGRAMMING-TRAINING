#Fancy number :
#1234 (increasing)

#4321 (decreasing)

#1567 (not fancy number)

num=input("Enter the numbers: ")
increasing=True
decreasing=True
for i in range(len(num)-1):
    if int(num[i+1])!=int(num[i])+1:
        increasing=False
    if int (num[i+1])!=int(num[i])-1:
        increasing=False

if increasing:
    print("fancy")

elif decreasing:    
    print("dec fancy")

else:
    print("Not fancy")