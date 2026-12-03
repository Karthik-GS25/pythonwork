# 02 nested function
# A nested function can access variables from its enclosing scope.

def process_marks(marks):
    def is_valid(mark):
        return 0 <= mark <= 100
    for mark in marks:
        if is_valid(mark):
            print(mark)

process_marks([89,45,90,100])
