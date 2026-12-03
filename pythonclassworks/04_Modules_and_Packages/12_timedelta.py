# 12 timedelta

from datetime import date, timedelta
today = date.today()
print("Today:", today)
print("After 10 days:", today + timedelta(days=10))
