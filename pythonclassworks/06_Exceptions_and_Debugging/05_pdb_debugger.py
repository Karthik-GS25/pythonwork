# 05 pdb debugger

# pdb can be used to set breakpoints in your code, allowing you to pause execution and inspect the state of your program at specific points. This can be helpful for identifying issues and understanding how your code is behaving.
# import commands are:
# 'n' to go to next line of code
# 'c' to continue execution until the next breakpoint
# 'q' to quit the debugger and exit the program
# 'p' to print the value of a variable or expression
# 'l' to list the source code around the current line
# 's' to step into a function call
# 'r' `to return from a function call
# 'w' to display the current stack trace

import pdb

marks = [80, 90, 75]

total = sum(marks)

pdb.set_trace()  # This will start the debugger at this point in the code.
average = total / len(marks)
print("Average marks:", average)
