# 04 logging

import logging

# this configures how logging messages should be displayed.
logging.basicConfig(
    level = logging.DEBUG,
    format = '%(levelname)s - %(message)s'
)

logging.debug("The program has started!!!")

age = int(input("Enter your age: "))

logging.info(f"User's age is: {age}") # Records the value entered by the user.

# Warning indicates that something may be wrong or reqiuires attention, but program doesn't necessarily stop.

if age < 0:
    logging.warning("The age entered is negative. Please check the input.")
    age = int(input("Please enter a valid age: "))
elif age < 18 or age >= 100:
    logging.warning("The age entered is not in the valid range. Please check the input.")
else:
    logging.info("The age entered is valid.")

logging.debug("The program has ended.")

# DEBUG - The program has started!!!
# Enter your age: 45
# INFO - User's age is: 45
# INFO - The age entered is valid.
# DEBUG - The program has ended.
