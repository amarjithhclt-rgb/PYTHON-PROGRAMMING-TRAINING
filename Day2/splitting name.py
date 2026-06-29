#Amarjith   rama   htij

name=input("Enter your name: ")
mid=len(name)//2

firstpart=name[:mid]   #runs from 0 to mid for [0:mid]
secondpart=name[mid:]  #runs from mid to last value

#reversing
revfirst=firstpart[::-1]
revsecond=secondpart[::-1]

result=revfirst+revsecond
print(result)