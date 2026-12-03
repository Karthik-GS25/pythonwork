# 14 copy image in chunks
# Copy 4096 bytes at a time until the source is exhausted.

with open("image.jpg", "rb") as source_file:
    with open("output_image_copy.jpg", "wb") as destination_file:
        chunk_count = 1
        # Read a 4096 byte chunk into memory
        while chunk := source_file.read(4096):
            destination_file.write(chunk)
            print(f"---- chunk # {chunk_count} ({len(chunk)} bytes) ---")
            print(f"Byte Preview: ", {chunk[:50]})
            print("-" * 40)
            chunk_count += 1
print("\nFile copy complete! total chunks processed: ", chunk_count - 1)
