# 13 tell

# The file pointer tell() indicates the current position in the file. It returns the number of bytes from the beginning of the file to the current position of the file pointer. This can be useful for tracking how much of the file has been read or written, and for seeking to specific positions within the file.

with open("student.txt", "r") as file:  # open the file in read mode using with statement
    print("Current position of the file pointer: ", file.tell())  # print the current position of the file pointer
    content = file.read(10)  # read the first 10 characters from the file
    print("Content read: \n", content)  # print the content read from the file
    print("Current position of the file pointer after reading 10 characters: ", file.tell())  # print the current position of the file pointer after reading
