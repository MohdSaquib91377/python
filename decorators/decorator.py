
import functools

def handle_exception(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        try:
            return func(*args,**kwargs)
        except Exception as e:
            print(f"{e}")

    return wrapper

@handle_exception
def divide(a,b):
    ''' Divide method'''
    return a/b


print(divide(10,2))
print(divide(2,0))

print(divide.__name__)