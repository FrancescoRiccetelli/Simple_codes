import datetime

eve_millennium = datetime.datetime(1999, 12, 31)

d = int(input("Day: "))
m = int(input("Month: "))
y = int(input("Year: "))

date = datetime.datetime(y,m,d)
difference =  eve_millennium - date
if date > eve_millennium:
    print(f"You weren't born yet on the eve of the new millennium.")
else:
    print(f"You were {difference.days} days old on the eve of the new millennium.")