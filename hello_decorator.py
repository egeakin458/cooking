def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@decorator
def say_whee():
    print("Whee!")


# @decorator is just a shorthand for say_whee = decorator(say_whee), Its how we apply a decorator to a function.
# Put simply, a decorator wraps a dunction, modifying its behavior.