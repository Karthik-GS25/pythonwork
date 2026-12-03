# Assignment 3 - Exception Handling, Scenario 1: Student Marks Management

# Custom exception for marks outside the permitted range.
class InvalidMarksError(Exception):
    pass


while True:
    try:
        name = input("Enter student name: ").strip()
        assert name != "", "Student name cannot be empty"

        # float raises ValueError if the input is not numeric.
        marks = float(input("Enter marks (0-100): "))
        if not 0 <= marks <= 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        # Append a valid record without deleting previous records.
        with open("student_records.txt", "a") as file:
            file.write(f"Name: {name}, Marks: {marks}\n")
        print("Record saved successfully")

    except AssertionError as e:
        print(e)
    except ValueError:
        print("Enter numeric marks only")
    except InvalidMarksError as e:
        print(e)
    except OSError as e:
        print("File error:", e)
    finally:
        # Runs whether an exception occurs or not.
        print("Record processing completed")

    choice = input("Enter another record? (yes/no): ").strip().lower()
    if choice != "yes":
        break
