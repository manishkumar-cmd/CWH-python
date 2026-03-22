def decorator(func):
    def wrapper():
        print("something is before")
        func()
        print("something is after")
    return wrapper
@decorator
def say_hello():
    print("hello")
    
say_hello()
# decorator(say_hello)()