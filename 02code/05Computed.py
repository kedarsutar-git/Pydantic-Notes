from pydantic import BaseModel,computed_field

class CartItems(BaseModel):
    user_id : int
    product_id:int
    price:int
    quantity:int

    @computed_field
    @property
    def total_amount(self) -> int:
        return self.price * self.quantity

object = CartItems(user_id=1,product_id=1,price=30000,quantity=5)
print(object)