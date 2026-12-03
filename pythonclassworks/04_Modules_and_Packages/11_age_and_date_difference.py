# 11 age and date difference

from datetime import date, datetime

dob = date(2003, 10, 24)
today = date.today()

age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age -= 1
print("Age: ", age)

start = date(2026, 1, 2)
end = date(2100, 1, 2)
end = end - start
print("difference is: ", end)
