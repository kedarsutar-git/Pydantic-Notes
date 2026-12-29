<div align="center">

# 🧬 Pydantic Course

### Data validation in Python: from function arguments to `.env` settings

`Python` · `Pydantic v2` · `FastAPI` · `LangChain` · `LangGraph`

</div>

> 💡 **How to use these notes:** every topic follows the same pattern: **🎯 Why → 💻 My code → 🖨️ Output → 🔍 Explanation → 🧰 Where it's used → ⚠️ Traps**.
> The code is from my own practice files. All outputs were produced by actually running them (Pydantic 2.14). Sample emails, mobile numbers and passwords are placeholders.

---

## 🗺️ Roadmap

| # | Topic | Practice file | Key tools |
|---|-------|---------------|-----------|
| 0 | What is Pydantic + setup | – | `pip install pydantic` |
| 1 | Function validation | `01Function_validations.py` | `@validate_call`, `StrictInt`, `PositiveInt`, `StrictFloat` |
| 2 | Class validation + typing | `02Class_validations.py` | `BaseModel`, `List`, `Literal`, `Optional` |
| 3 | Field validation | `03Field_validation.py` | `Field(..., ge, le, min_length, max_length, description)` |
| 4 | Custom validators | `04Field_and_model_validations.py` | `@field_validator`, `@model_validator` |
| 5 | Computed fields | `05Computed.py` | `@computed_field` + `@property` |
| 6 | `Annotated` types | `06Annotated.py` | `Annotated[type, Field(...)]` |
| 7 | Serialization & deserialization | `07Serialization & Deserialization.py` | `model_validate()`, `model_dump()` |
| 8 | Settings management | `08Settings.py` | `BaseSettings`, `SettingsConfigDict` |
| 9 | Fixes and improvements found in my code | – | – |
| 10 | Cheat sheet | – | – |

---

## 0. 🚀 What is Pydantic?

**🎯 Why it exists:** Python doesn't enforce type hints at run time. `age: int` happily accepts `"hello"`, and the bug explodes much later. **Pydantic** checks your data **when it enters your program**, converts it when that is safe, and raises a clear `ValidationError` when it isn't.

```mermaid
flowchart LR
    A["Raw data<br/>JSON, forms, env vars, LLM output"] --> B["Pydantic<br/>type hints + rules"]
    B -->|"valid"| C["Clean, typed object<br/>safe to use"]
    B -->|"invalid"| D["ValidationError<br/>field + reason"]
```

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install pydantic pydantic-settings
```

> ⚠️ **Version trap:** these notes are **Pydantic v2**. Old v1 tutorials use `@validator`, `.dict()`, `.parse_obj()`, `class Config`. In v2 they are `@field_validator`, `.model_dump()`, `.model_validate()`, `model_config`.

---

## 1. 🛡️ Function Validation: `@validate_call`

### 🎯 Why
You want a function to **reject bad arguments at the door**, without writing `isinstance` checks by hand.

### 💻 My code (`01Function_validations.py`)

```python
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
```

### 🖨️ Output

```text
5
5
5
5.0
```

### 🔍 Explanation

| Function | Types | What the call did |
|----------|-------|-------------------|
| `add_number("2", 3)` | `int, int` | `"2"` was **converted** to `2` (lax mode), result `5` |
| `add_number_strict(2, 3)` | `StrictInt` | Both are real ints, so no conversion was needed. Result `5` |
| `add_number_positive(2, 3)` | `StrictInt`, `PositiveInt` | `a` must be an exact int, `b` must be `> 0`. Both pass |
| `add_number_float(2, 3)` | `StrictFloat` | Ints are accepted and turned into floats. Result `5.0` |

**Lax vs strict**

| Type | `"2"` (string) | `2` (int) | `2.0` (float) |
|------|----------------|-----------|----------------|
| `int` | ✅ becomes `2` | ✅ | ✅ becomes `2` |
| `StrictInt` | ❌ error | ✅ | ❌ error |
| `StrictFloat` | ❌ error | ✅ becomes `2.0` | ✅ |
| `PositiveInt` | ✅ if `> 0` | ✅ if `> 0` | ✅ if whole and `> 0` |

### 🔬 What happens with bad input (real errors)

```text
add_number("two", 3)            -> Input should be a valid integer, unable to parse string as an integer
add_number_strict("2", 3)       -> Input should be a valid integer                        (int_type)
add_number_positive(2, 0)       -> Input should be greater than 0
add_number_float("2.0", 3.0)    -> Input should be a valid number                         (float_type)
```

### 🧰 Where it's used
- Guarding **helper and service functions** (price calculators, data-cleaning steps).
- **LangChain tools**: tool arguments are validated with Pydantic schemas too.
- Scripts and pipelines that receive values from files, CLI arguments or JSON.

### ⚠️ Traps
> **The return value is not validated.** In my code `add_number` is annotated `-> str`, but it returns an `int`, and the call still prints `5`. `@validate_call` only checks **arguments**. Fix the annotation (`-> int`) or use `@validate_call(validate_return=True)`.

---

## 2. 🏗️ Class Validation: `BaseModel` and `typing`

### 🎯 Why
Functions validate arguments. A **model** validates a whole **data structure** (a user, an order, an API payload) and keeps the clean result as an object.

### 💻 Part A: basic model, automatic conversion (`02Class_validations.py`)

```python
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
```

```text
21
kedar
<class 'int'>
```

**🔍 Explanation**
- `class User(BaseModel)` + type hints = a **schema**. Creating `User(...)` validates immediately.
- `user_id="12"` (a string) became the **integer** `12`: Pydantic **coerces** compatible values.
- Every field without a default is **required**.

### 💻 Part B: a missing required field

```python
class User(BaseModel):
    user_id:int
    name :str
    age:int
    is_active:bool

object = User(user_id="12",name = "kedar", age = 21)

# if we are not store the is_active=False pydantic gives the missing error
print(object.age)
```

```text
pydantic_core._pydantic_core.ValidationError: 1 validation error for User
is_active
  Field required [type=missing, input_value={'user_id': '12', 'name': 'kedar', 'age': 21}, input_type=dict]
```

**🔍 Explanation**
- `is_active` has no default and wasn't passed, so Pydantic raises `ValidationError` of type **`missing`**.
- The error names the **field**, the **reason** and the **input** it saw.
- ⚠️ This is an intentional demo, but the error **stops the script**, so Part C below never runs from the same file. In real code, catch it:

```python
from pydantic import ValidationError

try:
    User(user_id="12", name="kedar", age=21)
except ValidationError as e:
    print(e.errors())
```

### 💻 Part C: `List`, `Literal`, `Optional`

```python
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
```

```text
[23, 12]
i Phone
None
90000.0
```

**🔍 Explanation**

| Type hint | Meaning | In my example |
|-----------|---------|---------------|
| `List[PositiveInt]` | A list where **every item** must be an int `> 0` | `["23", "12"]` became `[23, 12]` |
| `Literal["online", "Cash"]` | The value must be **exactly one** of these | `"online"` is accepted |
| `Optional[str] = None` | May be a `str` or `None`, **default `None`** | `delivery_note` printed `None` |
| `float` | `90000` (int) became `90000.0` | price is a float |

### 🧰 Where it's used
- **FastAPI** request and response bodies are `BaseModel`s.
- **LangChain structured output**: `llm.with_structured_output(MyModel)` returns a validated object.
- Config objects, DTOs, anything parsed from JSON.

### ⚠️ Traps
> - **`Literal` is case-sensitive.** My model allows `"online"` and `"Cash"`, so `"cash"` would be **rejected**. Keep the casing consistent.
> - **`Optional[str]` alone does not mean optional.** Without `= None` the field is still **required**. The `= None` is what makes it optional.
> - **`object` is a built-in name.** My variable `object = User(...)` shadows Python's `object`. Use `user`, `order`, etc.
> - Conversion is **lossless only**: `22.0` becomes `22`, but `22.5` is rejected.

---

## 3. 📏 Field Validation: `Field(...)`

### 🎯 Why
A type says *what kind* of value. `Field` adds *rules* (ranges, lengths) and *documentation* (`description`).

### 💻 My code (`03Field_validation.py`)

```python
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

object = Employee(user_id=9,name = "kedar",salary=30000, Email="kedar@example.com")
print(object.user_id)
print(object.name)
print(object.salary)
print(object.Email)
```

### 🖨️ Output

```text
9
kedar
30000
kedar@example.com
```

### 🔍 Explanation

| Argument | Meaning | In my code |
|----------|---------|------------|
| `...` (Ellipsis) | Field is **required** | every field |
| `ge` / `le` | **g**reater-or-**e**qual / **l**ess-or-**e**qual | `user_id` must be 3 to 10, `salary` 12,000 to 300,000 |
| `min_length` / `max_length` | Length limits for text | `name`: 2 to 15 characters, `Email`: 6 to 50 |
| `description` | Human-readable documentation | appears in the JSON schema and FastAPI docs |

Other numeric operators: `gt` (greater than) and `lt` (less than). Text can also use `pattern=` (a regex).

### 🔬 What happens when the rules are broken (real errors)

`Employee(user_id=1, name="k", salary=500, Email="a@b")`:

```text
user_id | Input should be greater than or equal to 3
name    | String should have at least 2 characters
salary  | Input should be greater than or equal to 12000
Email   | String should have at least 6 characters
```

> Pydantic reports **all** failures at once, not just the first.

### 🧰 Where it's used
- Business rules such as salary ranges, username lengths, price limits.
- **LLM structured output:** the model reads each field's `description` to know what to put there.
- **API docs:** `description` and the limits show up in the auto-generated FastAPI docs.

### ⚠️ Traps
> - Defaults are **not validated**: `Field(default=99, le=5)` accepts the default silently.
> - For mutable defaults (lists, dicts) use `Field(default_factory=list)`.
> - A field named `Email` (capital E) means callers must pass `Email=...` exactly. Python convention is lowercase `email`.

---

## 4. 🧪 Custom Validators: `@field_validator` and `@model_validator`

### 🎯 Why
Built-in rules can't express everything ("mobile must start with 7, 8 or 9", "passwords must match"). Write your own checks.

```mermaid
flowchart LR
    A["Input data"] --> B["1. Type validation<br/>per field"]
    B --> C["2. @field_validator<br/>one field"]
    C --> D["3. @model_validator<br/>mode=after<br/>whole model"]
    D --> E["Valid object"]
    B -.->|"any step fails"| F["ValidationError"]
    C -.-> F
    D -.-> F
```

### 💻 Example 1: registration form (`04Field_and_model_validations.py`)

```python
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

object = Register(username="kedar_sutar",password="Secret@123",re_password="Secret@123",mobile=9876543210)
print(object.mobile)
print(object.username)
print(object.password)
print(object.re_password)
```

```text
9876543210
kedar_sutar
Secret@123
Secret@123
```

### 🔍 Explanation

**`@field_validator("mobile")`: checks one field**
- Receives the **value** after it has been converted to `int`.
- Rule 1: the number must have **10 digits**. Rule 2: the first digit must be **7, 8 or 9**.
- It **raises `ValueError`** when a rule fails and **returns the value** when it passes.

**`@model_validator(mode="after")`: checks several fields together**
- Runs **after** all fields are validated, so `self` is a complete model.
- Compares `password` with `re_password` (a field validator can't do that), then checks the length.
- It must **return `self`**.

### 🔬 What happens with bad input (real errors)

| Input | Error |
|-------|-------|
| `mobile=12345` | `Value error, Mobile number must be 10 digits.` |
| `mobile=6876543210` | `Value error, mobile number must be start with 7 or 8 or 9` |
| `re_password` different | `Value error, password do not match` |
| `password="abc"` (both same) | `Value error, password must be 8 character long` |

> Field validator errors show the **field name** (`mobile`). Model validator errors have **no field** (empty location).

### 💻 Example 2: cross-field check (`Events`)

```python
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
```

```text
AI Course
25
30
```

`Events(name="AI Course", start_date=30, end_date=25)` raises `Value error, Start date is must be before end date`.

### ⚖️ `@field_validator` vs `@model_validator`

| | `@field_validator` | `@model_validator` |
|---|--------------------|--------------------|
| **Scope** | One field | The whole model |
| **Use for** | Format rules on a single value | Rules that compare fields |
| **Receives** | `(cls, value)` | `mode="after"`: `(self)` · `mode="before"`: `(cls, raw_data)` |
| **Must return** | The value | `self` (after) or the data (before) |
| **Error location** | The field name | No specific field |
| **My examples** | Mobile number rules | Password match, start before end |

**`after` vs `before`:** `after` runs once types are valid (safe to compare). `before` runs on the **raw** input (use it to clean or reshape data; values may still be strings).

### 🧰 Where it's used
- **Signup and login forms** (password confirmation, phone and email formats).
- **Business rules** (end date after start date, discount less than price).
- Cleaning messy input before validation (`mode="before"`).

### ⚠️ Traps
> - Forgetting to **return** the value or `self`.
> - **Name collision:** my `Events` method is called `validate`, which **overrides** Pydantic's built-in `BaseModel.validate` (deprecated in v2). It works, but give it a unique name such as `check_dates`.
> - `@classmethod` under `@field_validator` is the documented style. My code omits it and it still works (Pydantic adds it), but write it explicitly.
> - Dates stored as `int` (`25`, `30`) work for a demo. For real dates use `datetime.date` so Pydantic parses `"2026-01-10"` for you.

---

## 5. 🧮 Computed Fields: `@computed_field`

### 🎯 Why
Some values are **derived** (cart total, full name). You don't want to store them, but you do want them in `print`, `model_dump()` and API responses.

### 💻 My code (`05Computed.py`)

```python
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
```

### 🖨️ Output

```text
user_id=1 product_id=1 price=30000 quantity=5 total_amount=150000
```

### 🔍 Explanation
- `@computed_field` goes on top and `@property` below it.
- **`-> int` is mandatory.** Without a return annotation, Pydantic raises a `PydanticUserError`.
- `total_amount` is **calculated on access** (`30000 × 5 = 150000`), so it always matches the current `price` and `quantity`.
- It appears in the printed object and in the dumps:

```python
object.model_dump()
# {'user_id': 1, 'product_id': 1, 'price': 30000, 'quantity': 5, 'total_amount': 150000}
object.model_dump_json()
# {"user_id":1,"product_id":1,"price":30000,"quantity":5,"total_amount":150000}
```

- Change `quantity` to `2` and `total_amount` becomes `60000` automatically.

### 🧰 Where it's used
- **API responses** that include totals, taxes, `full_name`, `is_expired`, without storing duplicate data.
- Reports and invoices.

### ⚠️ Traps
> - It is **read-only**. Assigning to `total_amount` raises `AttributeError` (no setter).
> - A plain `@property` (without `@computed_field`) works too, but is **not included** in `model_dump()`.

---

## 6. 🧷 `Annotated` Types

### 🎯 Why
`Annotated[type, metadata]` attaches rules to a type. It keeps the rule **next to the type**, and a constrained type can be **defined once and reused**.

### 💻 My code (`06Annotated.py`)

```python
from pydantic import BaseModel,Field
from typing import Annotated

class User(BaseModel):
    name : Annotated[str, Field(...,min_length=5,max_length=10)]
    age : Annotated[int, Field(...,ge = 18)]
    weight : Annotated[float, Field(...,ge = 45)]

object = User(name = "kedar",age=22,weight=70)

print(object)
```

### 🖨️ Output

```text
name='kedar' age=22 weight=70.0
```

### 🔍 Explanation
- `Annotated[str, Field(..., min_length=5, max_length=10)]` means "a `str`, **plus** these rules".
- `age` must be `>= 18`, `weight` must be `>= 45`. Passing `weight=70` (int) printed as `70.0` (converted to float).
- It behaves exactly like writing `name: str = Field(..., min_length=5, max_length=10)`. The difference is **reusability**:

```python
Name = Annotated[str, Field(min_length=5, max_length=10)]
Age  = Annotated[int, Field(ge=18)]

class Student(BaseModel):
    name: Name
    age: Age

class Teacher(BaseModel):
    name: Name          # same rule, defined once
    age: Age
```

### 🔬 Real errors for `User(name="abc", age=17, weight=40)`

```text
name   | String should have at least 5 characters
age    | Input should be greater than or equal to 18
weight | Input should be greater than or equal to 45
```

### 🧰 Where it's used: **LangGraph and GenAI state graphs**
`Annotated`'s extra argument is **metadata that other libraries can read**. LangGraph uses it to say **how to merge** a node's update into the shared state:

```python
# Not run here (needs: pip install langgraph)
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]    # reducer: APPEND new messages
    count: int                                 # no reducer: new value REPLACES the old one
```

Without the reducer, each node's `{"messages": [...]}` would **overwrite** the chat history. With `add_messages`, it is **appended**. FastAPI also uses `Annotated` for `Query(...)`, `Path(...)`, `Depends(...)`.

### ⚠️ Traps
> - Put **the real type first**, then metadata: `Annotated[int, Field(...)]`.
> - In `Annotated`, `Field(...)` marks "required"; defaults are best given with `= value` on the field instead.

---

## 7. 🔄 Serialization & Deserialization

### 🎯 Why
Data keeps crossing boundaries: JSON **in** from a client, dict or JSON **out** to a database or response. Pydantic converts in both directions.

```mermaid
flowchart LR
    A["Python dict / JSON<br/>(client, file, database)"] -->|"Deserialization<br/>model_validate(data)<br/>or Student(**data)"| B["Pydantic object<br/>validated"]
    B -->|"Serialization<br/>model_dump()"| C["Python dict"]
    B -->|"model_dump_json()"| D["JSON string"]
```

### 💻 My code (`07Serialization & Deserialization.py`)

```python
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
    "email":"kedar@example.com",
    "age":22,
    "branch":"CSE(AIML)",
    "sem":3,
    "address":"pune-baramati"
    }

# object = Student(**data)  # Convert the python dict to pydantic class
object = Student.model_validate(data)  # Convert the python dict to pydantic class
print(object)

print(object.model_dump())  # Convert the pydantic class to python dict
```

### 🖨️ Output

```text
name='kedar' email='kedar@example.com' age=22 branch='CSE(AIML)' sem=3 address='pune-baramati'
{'name': 'kedar', 'email': 'kedar@example.com', 'age': 22, 'branch': 'CSE(AIML)', 'sem': 3, 'address': 'pune-baramati'}
```

### 🔍 Explanation

| Term | Direction | Method | Result |
|------|-----------|--------|--------|
| **Deserialization** | dict → model | `Student.model_validate(data)` (or `Student(**data)`) | `Student` object |
| **Serialization** | model → dict | `object.model_dump()` | plain `dict` |

- `model_validate(data)` **validates** while converting, the same as `Student(**data)`. If `"age": "22"` were a string, it would become `22`.
- `model_dump()` **doesn't validate**: it just turns the object into a dict.
- Related methods:

```python
object.model_dump_json()                         # model -> JSON string
Student.model_validate_json('{"name": "k", ...}')  # JSON string -> model
object.model_dump(include={"name", "email"})     # {'name': 'kedar', 'email': 'kedar@example.com'}
object.model_dump(exclude={"address"})           # leave fields out
```

| | `model_validate()` | `model_dump()` |
|---|--------------------|----------------|
| Direction | dict → model | model → dict |
| Called on | The **class** | An **instance** |
| Validates? | ✅ | ❌ |
| JSON twin | `model_validate_json()` | `model_dump_json()` |

### 🧰 Where it's used (FastAPI workflow)
1. Client sends JSON → FastAPI calls **`model_validate`** for you.
2. You call **`payload.model_dump()`** to get a dict for a database insert.
3. A DB row (dict) → **`Student.model_validate(row)`** → returned as a response model.
4. `model_dump(exclude={"password"})` removes secrets before sending data back.

### ⚠️ Traps
> - Missing keys raise `ValidationError` (`Student.model_validate({"name": "k"})` → `email`, `age`, `branch`, `sem`, `address` all `Field required`).
> - `model_dump()` keeps Python types (a `date` stays a `date`). Use `model_dump(mode="json")` or `model_dump_json()` for JSON-safe values.
> - `.dict()` and `.parse_obj()` still exist in v2 but are **deprecated**.

---

## 8. ⚙️ Settings Management: `BaseSettings`

### 🎯 Why
API keys and database credentials must **not be hard-coded** or scattered through `os.getenv(...)` calls. `BaseSettings` loads them from **environment variables and `.env` files** and **validates** them like any model.

```bash
pip install pydantic-settings
```

### 💻 My code (`08Settings.py`)

```python
from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file = ".env")

    API_KEY :str
    DB_USER_NAME :str
    DB_PASSWORD :str

object =  Settings()
print(object.API_KEY)
print(object.DB_USER_NAME)
print(object.DB_PASSWORD)
```

`.env` file (placeholders)

```text
API_KEY=sk-test-123
DB_USER_NAME=admin
DB_PASSWORD=pass@123
```

### 🖨️ Output

```text
sk-test-123
admin
pass@123
```

### 🔍 Explanation
- `model_config = SettingsConfigDict(env_file=".env")` tells Pydantic **which file to read**.
- Each field (`API_KEY`, `DB_USER_NAME`, `DB_PASSWORD`) is filled from the **environment variable with the same name**. Matching is **case-insensitive**, so `api_key=...` in the `.env` also works.
- Values are **validated**: all three are `str`, and all are **required**. Missing ones fail at startup:

```text
3 validation errors for Settings
API_KEY        Field required
DB_USER_NAME   Field required
DB_PASSWORD    Field required
```

**Priority order (highest first)**

```mermaid
flowchart LR
    A["1. Values passed in code<br/>Settings(API_KEY=...)"] --> B["2. Real environment variables<br/>(shell, server)"] --> C["3. .env file"] --> D["4. Field defaults"]
```

I confirmed it: `API_KEY=from-shell python 08Settings.py` printed `from-shell` instead of the `.env` value. That is why the same code works locally (`.env`) and in production (server environment variables).

### 🧰 Where it's used
- **LLM API keys** (OpenAI, Groq, Gemini), database URLs, feature flags.
- One `Settings()` object imported across the whole FastAPI or LangChain app.
- Deployments (Docker, cloud): switch config without changing code.

### 🔒 Hide secrets with `SecretStr`

My code prints the API key and password. That's fine for learning, but secrets must never reach logs. `SecretStr` masks them:

```python
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    API_KEY: SecretStr

s = Settings()
print(s.API_KEY)                      # **********
print(s.API_KEY.get_secret_value())   # the real value, only when you need it
```

### ⚠️ Traps

> - 🔒 **Never commit `.env`.** Add it to `.gitignore` and commit a `.env.example` with fake values.
> - **Extra variables in `.env` cause an error.** If the file contains a key your class doesn't declare (for example `OTHER=1`), you get `Extra inputs are not permitted`. Declare it, or add `extra="ignore"` to `SettingsConfigDict`.
> - `load_dotenv()` is **not needed** with `BaseSettings(env_file=...)`.
> - The `.env` path is relative to where you **run** the program.

---

## 9. 🛠️ Fixes and Improvements Found in My Code

| File | Issue | Fix |
|------|-------|-----|
| `01` | `add_number(...) -> str` but returns an `int`; the return value isn't validated | Annotate `-> int`, or use `@validate_call(validate_return=True)` |
| `02` | Variable named `object` shadows Python's built-in | Use a meaningful name (`user`, `order`) |
| `02` | Part B intentionally raises `ValidationError` and stops the script | Wrap in `try / except ValidationError` |
| `02` | `Literal["online", "Cash"]` mixes casing | Use consistent casing, e.g. `"online"`, `"cash"` |
| `03` | Field named `Email` (capital E) | Use lowercase `email` |
| `04` | Method named `validate` overrides `BaseModel.validate` | Rename it, e.g. `check_dates` |
| `04` | `@field_validator` without `@classmethod` (works, but undocumented style) | Add `@classmethod` |
| `04` | `start_date` / `end_date` stored as `int` | Use `datetime.date` |
| `04` | Mobile numbers starting with `6` are rejected | Allow `6` too if your region uses it (`"6789"`) |
| `04` | `mobile: int` loses leading zeros | For phone numbers, a `str` with a pattern is safer |
| `08` | Prints the API key and password | Use `SecretStr`, and don't print secrets |

---

## 10. 📌 Cheat Sheet

| I want to... | Use |
|--------------|-----|
| Validate function arguments | `@validate_call` |
| Refuse type conversion | `StrictInt`, `StrictFloat`, `StrictStr` |
| Number must be `> 0` | `PositiveInt` or `Field(gt=0)` |
| Validate a data structure | `class X(BaseModel)` |
| List, fixed values, optional | `List[T]`, `Literal[...]`, `Optional[T] = None` |
| Range and length rules | `Field(ge=, le=, min_length=, max_length=)` |
| Required field | `Field(...)` |
| Check one field | `@field_validator("f")` (raise `ValueError`, return value) |
| Check several fields | `@model_validator(mode="after")` (return `self`) |
| Derived value in output | `@computed_field` + `@property` + return type |
| Reusable constrained type | `Annotated[int, Field(ge=18)]` |
| Merge rule in LangGraph state | `Annotated[list, add_messages]` |
| dict → model | `Model.model_validate(d)` / `Model(**d)` |
| model → dict / JSON | `m.model_dump()` / `m.model_dump_json()` |
| Load `.env` and env vars | `BaseSettings` + `SettingsConfigDict(env_file=".env")` |
| Hide secrets | `SecretStr` |

<div align="center">

⭐ **Describe your data once with type hints and `Field`, add validators for rules that need code, and let Pydantic reject everything else at the door.**

</div>