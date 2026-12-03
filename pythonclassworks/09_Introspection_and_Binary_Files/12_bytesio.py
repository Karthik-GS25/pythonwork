# 12 bytesio

from io import BytesIO

stream = BytesIO()
stream.write(b"Hello MCA") # Writes bytes to the stream
print("Position after writting: ", stream.tell()) # returns the current
stream.seek(0) # move the position to the beginning
data = stream.read() # Reads bytes from the urrent position
print("Data: ", data)
print("getvalue(): ", stream.getvalue())
print("As text: ", data.decode("utf-8"))
