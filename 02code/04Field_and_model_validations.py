from pydantic import BaseModel,Field,field_validator,model_validator


# field_validator : field_validator is used to validate the single field value
# model_validator : model_validator is used to validate the multiple field value


# Ex:1
class Register(BaseModel):
    username : str = Field(...,max_length=25)
    password : str
    re_password : str
    mobile : int

    @field_validator("mobile")
    def validate_mobile(cls,value):
        if len(str(value)) != 10:
            raise ValueError("Mobile number must be 10 digits.")
        
        if str(value)[0] not in ['7','8','9']:
            raise ValueError("mobile number must be start with 7 or 8 or 9")

        
        return value


    @model_validator(mode="after",)
    def validate_password(self):
        if self.password != self.re_password:
            raise ValueError("password do not match")

        if len(self.password) < 8:
            raise ValueError("password must be 8 character long")

        return self
    
object = Register(username="kedar-sutar0048",password="kedar@2005",re_password="kedar@2005",mobile=9699689061)
print(object.mobile)
print(object.username)
print(object.password)
print(object.re_password)



# EX:2
from pydantic import BaseModel,field_validator,model_validator
class Events(BaseModel):
    name :str
    start_date :int
    end_date :int

    @model_validator(mode = "after")
    def validate(self):
        if self.start_date > self.end_date:
            raise ValueError("Start date is must be before end date")

        return self

object = Events(name = "AI Course",start_date= 25,end_date=30)

print(object.name)
print(object.start_date)
print(object.end_date)


