ticket=int(input("Enter the number of tickets: "))
price=200
category=int(input("Enter you category 0(no student) or 1(student): "))
amount=price*ticket
discount=0
if ticket>15:
    discount+=20
    
if category==1:
    discount+=5

if discount>0:
    amount=amount-(amount*discount/100)        

    if ticket>15 and category==1:
        print('discount applied')

    elif ticket>15:
        print("max discount")

    else:
        print("student discount only") 
else:
    print("No discount")
print("total amount:",amount)
