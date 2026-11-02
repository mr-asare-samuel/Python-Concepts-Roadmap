def shout(text):
    return text.upper()

yell = shout            # another name for the same function
print(yell("hi"))             # 'HI'

def apply(func, value):
    return func(value)

print(apply(shout, "x"))    # 'X'



def log_calls(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b=0):
    return a + b


print("       ")
print(add(2, b=3))


### Always use `functools.wraps`

# Without it, the decorated function loses its identity:

import functools

def log_calls(func):
    @functools.wraps(func)              # copies name, docstring, etc.
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    """Add two numbers."""     # it gets the docstring from here
    return a + b


print("       ")
print(add.__name__)     # 'add'
print(add.__doc__)      # 'Add two numbers.'



# Timer

import time, functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.2f}s")
    return wrapper

@timer
def slow():
    time.sleep(0.1)
    return "done"

print("  ")
print(slow())
# slow took 0.10s



# Decorators with arguments 
"""
Sometimes you want `@repeat(3)` or `@require_role("admin")`. That needs **three layers**:

1. The outer function takes the arguments and returns the decorator.
2. The decorator takes the function and returns the wrapper.
3. The wrapper does the work.

"""

def repeat(times):                          # layer 1: the arguments
    def decorator(func):                    # layer 2: the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):       # layer 3: the call
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def hi():
    print("hi")

print(hi())


# Role check decorator

class PermissionDeniedError(Exception):
    pass

def require_role(role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user, *args, **kwargs):
            if user["role"] != role:
                raise PermissionDeniedError(f"{role} role required")
            return func(user, *args, **kwargs)
        return wrapper
    return decorator

@require_role("admin")
def delete_user(user, name):
    return f"{name} deleted"

delete_user({"role": "admin"}, "ama")    # 'ama deleted'
# delete_user({"role": "user"}, "ama")     # PermissionDeniedError: admin role required



"""
## Class-based decorators

A class with `__call__` can act as a decorator. Useful when you need to keep state, like a counter.

"""

class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):    # __call__ is what makes an object callable like a function.
        self.count += 1
        return self.func(*args, **kwargs)

@CountCalls
def ping():
    return "pong"


print("  ")
ping()
ping()
print(ping.count)      # 2