# 12 count using loop

# without using builtin statements the same above code is printed

with open("student.txt", "r") as file:
    line_count = 0
    word_count = 0
    character_count = 0

    for line in file:
        line_count += 1  # increment the line count for each line read
        word_count += len(line.split())  # increment the word count by splitting the line into words and counting them
        character_count += len(line)  # increment the character count by counting the length of the line

print("Number of lines: ", line_count)
print("Number of words: ", word_count)
print("Number of characters: ", character_count)
