# 09 file properties

file = open("student.txt", "r+")  # open the file in readwrite mode
read_content = file.read()  # read the entire content of the file
file.write("\nThank you for reading!")  # write a new line to the file
print("Read_content: \n", read_content)  # print the content read from the file
print("file Name: ", file.name)  # print the name of the file
print("file Mode: ", file.mode)  # print the mode in which the file was opened
print("file Closed: ", file.closed)  # print whether the file is closed or not
file.close()
