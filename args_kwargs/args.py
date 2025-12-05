'''
Flexible Calculator ??

Create a function called calculate that:

takes any number of positional arguments (*args)

takes an operation keyword argument (operation="add" or "mul")

returns the result of applying the operation to all the numbers

Requirements:

If operation="add", add all numbers.

If operation="mul", multiply all numbers.

If no numbers are given, return None.

If an invalid operation is given, return "Invalid operation".

Example:

calculate(2, 3, 4, operation="add")  # → 9
calculate(2, 3, 4, operation="mul")  # → 24
calculate(operation="add")           # → None

'''

def calculate(*number, operation):
    const_n = 1
    if operation =="add":
        return sum(number)
    elif operation == "mul":
        for n in number:
            const_n = n * const_n
        return const_n
    
    elif len(number) == 0:
        return None
    else: 
        return "invalida operation"
    
print(calculate(1,2,3,operation="add"))
    
print(calculate(1,2,3,operation="mul"))

print(calculate(1,2,operation="invalid operation"))

        
