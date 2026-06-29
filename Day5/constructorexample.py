#Parameterized Constructor 
class Student:
    batch=4  #DATA
    def __init__(self,name): #METHOD    #init-initialise
        self.name=name
        print(self.name)


#Create the Instance/Object of Class
s1=Student("Amarjith")
print(s1.name)