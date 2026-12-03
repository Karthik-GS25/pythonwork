# 14 even iterator
# Demonstrate the classroom concept with a small example.

class Even:
    def __init__(self, start, end):
        self.current = start
        self.end = end

        if self.current%2 != 0:
            self.current += 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.end:
            value=self.current
            self.current += 2
            return value
        raise StopIteration

obj=Even(2,10)
print(obj)
for i in obj:
    print(i,end=" ")
