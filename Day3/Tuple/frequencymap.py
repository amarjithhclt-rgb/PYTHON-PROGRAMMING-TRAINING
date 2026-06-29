numbers=list(map(int,input("Enter the list: ").split()))
k=int(input("Enter the thrushold value k: "))
freq=dict()

for num in numbers:
    freq[num]=freq.get(num,0)+1

for num,count in freq.items():
    if count>k:
        print(f"{num}:{count}times")

#Enter the list: 1 2 1 2 3 3 1 2
#Enter the thrushold value k: 2
#1:3times
#2:3times

