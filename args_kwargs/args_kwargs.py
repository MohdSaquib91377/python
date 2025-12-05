'''
Dynamic Object Builder ??

Write a function create_object that:

accepts any number of attributes using **kwargs

returns a custom object (a simple class instance)

the object should dynamically receive the attributes passed in

Requirements:

The function must define a class inside it.

It must attach all keyword arguments as properties.

If no kwargs are provided, return an empty object.


Example:

obj = create_object(name="Laptop", price=999, brand="Dell")

print(obj.name)   # Laptop
print(obj.price)  # 999
print(obj.brand)  # Dell

'''




def create_obj(**kwargs):

    class DynamicObj:
        pass

    obj = DynamicObj()

    for key,val in kwargs.items():
        setattr(obj,key,val)
    
    return obj

user = create_obj(**{"name":"Ansh sharma","age":23,"designation":"ML"})

print(user.name)
print(user.age)
print(user.designation)

user.name="saquib" # setattr(x,y,v) == x.y = v

print(user.name)