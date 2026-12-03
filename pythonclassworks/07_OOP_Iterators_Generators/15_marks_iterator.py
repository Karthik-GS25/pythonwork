# 15 marks iterator
# Demonstrate the classroom concept with a small example.

class Marks:
    def __init__(self, marks):
        self.marks = marks
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.marks):
            value = self.marks[self.index]
            self.index += 1
            return value
        raise StopIteration

    def total_marks(self):
        return sum(self.marks)

    def average_marks(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0

student_marks = Marks([85, 90, 78, 83, 88])

# Using next() with the iterator
print("\nUsing next() with the iterator:")
iterator_marks = iter(student_marks)
print(next(iterator_marks))  # Output: 85
print(next(iterator_marks))  # Output: 90
print(next(iterator_marks))  # Output: 78
print(next(iterator_marks))  # Output: 83
print(next(iterator_marks))  # Output: 88
# print(next(iterator_marks))  # Raises StopIteration

print("\nIterating over student_marks using a for loop:")

student_marks = Marks([85, 90, 78, 83, 88])

for mark in student_marks:
    print(mark)

print("Total marks:", student_marks.total_marks())
print("Average marks:", student_marks.average_marks())
