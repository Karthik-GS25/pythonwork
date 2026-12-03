# 07 encoding

# encoding and decoding
text = "ನಿಮಗೆ ಯಾವ ಆಟ ಇಷ್ಟ Which sport do you like"
encoded_text = text.encode("utf-8") # converts a string into bytes

print(encoded_text)
print(encoded_text.decode("utf-8")) # converts bytes into a string
