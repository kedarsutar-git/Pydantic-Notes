from pydantic import validate_call,StrictInt,PositiveInt,StrictFloat,StrictBool

@validate_call
def add_number(a:int,b:int) ->str:
    return a + b

print(add_number("2",3))


@validate_call
def add_number_strict(a:StrictInt,b:StrictInt):
    return a + b
print(add_number_strict(2,3))


@validate_call
def add_number_positive(a:StrictInt,b:PositiveInt):
    return a + b
print(add_number_positive(2,3))


@validate_call
def add_number_float(a:StrictFloat,b:StrictFloat):
    
    return a + b

print(add_number_float(2,3))


