# 01
before
inside
after
1350


# Q2
def log_call(func):
    def wrapper(total):
        print("Calling the function")
        result = func(total)
        return result

    return wrapper


@log_call
def add_delivery(total):
    return total + 350


print(add_delivery(1000))
