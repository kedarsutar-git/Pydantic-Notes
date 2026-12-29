from pydantic import BaseModel

class User(BaseModel):
    user_id:int
    name :str
    age:int
    is_active:bool

object = User(user_id="12",name = "kedar", age = 21, is_active=False)

# we store the user_id in str formates but pydantic are convert into the integer
print(object.age)
print(object.name)
print(type(object.user_id))   # int 




class User(BaseModel):
    user_id:int
    name :str
    age:int
    is_active:bool

object = User(user_id="12",name = "kedar", age = 21)

# if we are not store the is_active=False pydantic gives the missing error 
print(object.age)



from pydantic import BaseModel,PositiveInt
from typing import List,Literal,Optional

class Orders(BaseModel):
    product_id : List[PositiveInt]
    product_name : str
    price : float
    payment_mode : Literal["online","Cash"]
    delivery_note : Optional[str] = None


# we are store the list of product_id in str formates but pydantic are convert into the integer
# Literal gives 
object = Orders(product_id=["23","12"],product_name="i Phone",price=90000,payment_mode="online")
print(object.product_id)
print(object.product_name)
print(object.delivery_note)  # delivery_note is optinal 
print(object.price)



    