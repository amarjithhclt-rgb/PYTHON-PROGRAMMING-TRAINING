class Student:
    #DATA
    name="Amarjith"
    age=22
    #METHOD
    def add(a,b):
        return a+b
    
#MAIN
s1=Student() #default constructor
print(s1.add(10,10))
print(s1.age)
print(s1.name)