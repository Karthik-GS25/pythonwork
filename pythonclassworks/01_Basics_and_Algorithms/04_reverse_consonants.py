# 04 reverse consonants

word = "Hello World"
letters = list(word)
vowels = "aeiouAEIOU"
left, right = 0, len(letters) - 1
# Skip vowels and non-letters, then swap consonants.
while left < right:
    if letters[left] in vowels or not letters[left].isalpha():
        left += 1
    elif letters[right] in vowels or not letters[right].isalpha():
        right -= 1
    else:
        letters[left], letters[right] = letters[right], letters[left]
        left += 1
        right -= 1
print("".join(letters))
