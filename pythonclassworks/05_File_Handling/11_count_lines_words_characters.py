# 11 count lines words characters

# counting lines, words and characters in a file

with open("student.txt", "r") as file:  # open the file in read mode using with statement
    content = file.read()  # read the entire content of the file
lines = content.splitlines()  # split the content into lines
words = content.split()  # split the content into words
characters = len(content) # count the number of characters in the content

print("Number of lines: ", len(lines))
print("Number of words: ", len(words))
print("Number of characters: ", characters)
