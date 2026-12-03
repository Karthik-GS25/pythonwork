# 06 search records

# Read one record at a time instead of loading the whole file.
search_id = input("Enter record ID: ").strip()
found = False
with open("large.txt", "r", encoding="utf-8") as file:
    for line in file:
        record_id = line.split(":")[0].split()[-1]
        if record_id == search_id:
            print("Record found:", line.strip())
            found = True
            break
if not found:
    print("Record not found")
