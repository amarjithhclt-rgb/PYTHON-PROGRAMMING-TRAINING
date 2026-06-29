day=input("Enter the day").strip()
# Remove leading and trailing spaces
attendees=int(input("Enter the attendees"))
def classifysuccessofparty(day,attendees):
    weekdays=("mon","tue","wed","thurs")
    weekends=("fri","sat","sun")
    if day not in weekdays and day not in weekends:
       return"Invalid day"

    if day in weekdays:
        if 700<=attendees<=1000:
            return "Successful"
        else:
            return "unsuccessful"
    
        if day in weekends:
            if attendees>=1500:
               return "successful"
            else:
               return "unsuccessful"
result=classifysuccessofparty(day,attendees)
print(result)