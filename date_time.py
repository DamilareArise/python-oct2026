import datetime as dt

mydate = dt.datetime.now()
# print(mydate)
# print(mydate.date())
# print(mydate.time())
# print(mydate.month)
# print(mydate.year)
# print(mydate.hour)


setdate = dt.datetime(2026, 12, 25, 12, 0,)
# print(setdate)

# print(setdate.strftime("%d/%m/%Y, %H:%M%p"))

# dob = input("MM/YYYY: ")
# print(type(dob))

# dob_dt = dt.datetime.strptime(dob, "%m/%Y")
# print(dob_dt.year)

# print(mydate.year - dob_dt.year)


print(mydate + dt.timedelta(days=50))