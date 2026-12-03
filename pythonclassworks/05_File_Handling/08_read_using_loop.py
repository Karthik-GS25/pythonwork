# 08 read using loop

file = open("student.txt", "r")  # open the file in read mode
for line in file:
    print(line.strip()) # strip() method is used to remove any leading and trailing whitespace characters from the line before printing it. This ensures that the output is clean and does not contain any unnecessary spaces or newline characters.
file.close()  # close the file after reading
