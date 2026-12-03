# 01 basic closure
# A nested function can access variables from its enclosing scope.

def outer():
    message="hello MCA students"
    def inner():
        print(message)
    return inner

greet=outer()
greet()
print("Inspect closure",greet)
print("Inspect using __closure__",greet.__closure__)
print("cell connect",greet.__closure__[0].cell_contents)
