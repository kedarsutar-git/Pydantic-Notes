# Serialization : convert the pydantic class to python dict
# Deserialization :  convert the python dict to pydantic class

from pydantic import BaseModel

class Student(BaseModel):
    name : str
    email : str
    age :int
    branch:str
    sem:int
    address:str

data = {
    "name":"kedar",
    "email":"kedar.sutar400@gmail.com",
    "age":22,
    "branch":"CSE(AIML)",
    "sem":3,
    "address":"pune-baramati"
    }

# object = Student(**data)  # Convert the python dict to pydantic class
object = Student.model_validate(data)  # Convert the python dict to pydantic class
print(object)


print(object.model_dump())  # Convert the pydantic class to python dict

