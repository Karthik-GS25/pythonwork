# 13 pickle student records
# Completed missing imports, inputs and exit in the original exercise.

import os
import pickle

FILENAME = "student_records.pkl"

# Only load pickle files that you created and trust.
def load_records():
    if os.path.exists(FILENAME):
        with open(FILENAME, "rb") as file:
            return pickle.load(file)
    return []

def save_records(records):
    with open(FILENAME, "wb") as file:
        pickle.dump(records, file)

def add_student(records):
    roll_no = input("Roll number: ").strip()
    if any(s["roll_no"] == roll_no for s in records):
        print("Roll number already exists")
        return
    name = input("Name: ")
    marks = float(input("Marks: "))
    records.append({"roll_no": roll_no, "name": name, "marks": marks})
    save_records(records)
    print("Student record saved")

def display_students(records):
    for student in records:
        print(student)

def search_student(records):
    roll_no = input("Roll number to search: ").strip()
    for student in records:
        if student["roll_no"] == roll_no:
            print(student)
            return
    print("Student not found")

records = load_records()
while True:
    print("1. Add  2. Display  3. Search  4. Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_student(records)
    elif choice == "2":
        display_students(records)
    elif choice == "3":
        search_student(records)
    elif choice == "4":
        break
    else:
        print("Invalid choice")
