print("Calendar 📆")
print("-----------------")
from datetime import date
#ask the user for year, month, and day
y = int(input("Year: "))
m = int(input("Month: "))
d = int(input("Day: "))

#make the date as object
dt = date(y, m, d)

#find the weekday number
weekday_number = dt.weekday()

#map that number to a name
WEEKDAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday_name = WEEKDAY_NAMES[weekday_number]

print("That day is a", weekday_name)
