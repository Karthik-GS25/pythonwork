# 09 flush

with open("status.txt", "w", encoding="utf-8") as file:
    file.write("Processing started\n")
    # Send buffered data to the underlying file immediately.
    file.flush()
    file.write("Flushing completed!")
