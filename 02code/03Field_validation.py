from pydantic import BaseModel,Field

class Employee(BaseModel):
    user_id:int = Field(
        ...,
        ge=3,
        le=10
    )

    name : str = Field(
        ...,
        max_length=15,
        min_length=2,
        description="user Name"
    )

    salary : int = Field(
        ...,
        ge=12000,
        le=300000
    )

    Email : str = Field(
        ...,
        min_length=6,
        max_length=50
    )


object = Employee(user_id=9,name = "kedar",salary=30000, Email="kedar.sutar400@gmail.com")
print(object.user_id)
print(object.name)
print(object.salary)
print(object.Email)
