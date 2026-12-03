# 10 append with

# the with statement automatically closes the file after the block of code is executed, even if an exception occurs. This is a good practice to ensure that files are properly closed and resources are released.

with open("student.txt", "a") as file:  # open the file in read mode using with statement
    name = input("Enter new student name: ")  # prompt the user to enter a new student name
    file.write(name + "\n")  # write the new student name to the file
print("Students added sucessfully!")  # print a success message after adding the student name
print("file Closed: ", file.closed)  # print whether the file is closed or not after the with block
