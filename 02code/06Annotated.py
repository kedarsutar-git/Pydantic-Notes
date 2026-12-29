from pydantic import BaseModel,Field
from typing import Annotated

class User(BaseModel):
    name : Annotated[str, Field(...,min_length=5,max_length=10)]
    age : Annotated[int, Field(...,ge = 18)]
    weight : Annotated[float, Field(...,ge = 45)]

object = User(name = "kedar",age=22,weight=70)

print(object)