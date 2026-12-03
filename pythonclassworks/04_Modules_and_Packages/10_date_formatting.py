# 10 date formatting

from datetime import datetime

now = datetime.now()

print("Current date and time: ", now)
print(now.strftime("%d-%m-%y"))
print(now.strftime("%d/%m/%y"))
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%B-%m-%Y"))
