rain=int(input("Enter the power of rain in mm: "))
if rain>0 and rain<1:
    print("No rain")

elif rain>=1 and rain<5:
    print("Light rain")

elif rain>=5 and rain<10:
    print("Moderate rain")   

elif rain>10:
    print("Heavy rain")         