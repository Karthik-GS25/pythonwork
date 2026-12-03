# 08 buffering

with open("output.txt", "w", encoding = "utf-8", buffering = 4096) as file:
    for i in range(1001):
        file.write(f"Student record {i + 1}\n")

print("Records written successfully!")
