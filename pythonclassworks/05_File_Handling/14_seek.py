# 14 seek

# seek() moves the file pointer to the specific position in the file. It takes an integer argument that specifies the number of bytes to move the file pointer from the beginning of the file.

with open("student.txt", "r") as file:  # open the file in read mode using with statement
    print(file.read(10))  # read the first 10 characters from the file
    print("Position before seek: ", file.tell())  # print the current position of the file pointer before seeking
    file.seek(20)  # move the file pointer to the 5th byte of the file (we redirect from where to start reading the file, DEFAULT VALUE IS 0, which means the beginning of the file)
    print("Position after seek: ", file.tell())  # print the current position of the file pointer after seeking
    print(file.read(6))  # read the next 6 characters from the file after seeking
