<div align="center">

# Pydantic Notes

**Hands-on notes and practice scripts for learning data validation in Python with Pydantic v2.**

`Python` · `Pydantic v2` · `pydantic-settings` · `FastAPI` · `LangChain` · `LangGraph`

</div>

This repository documents my journey through **Pydantic v2** — from validating function arguments to managing environment-based settings with `.env` files. It pairs structured course notes in [`01Notes/main.md`](./01Notes/main.md) with runnable practice scripts in [`02code/`](./02code/).

---

## Repository Structure

```text
Pydantic-Notes/
├── 01Notes/
│   └── main.md                              # Complete Pydantic v2 notes, diagrams & cheat sheet
├── 02code/
│   ├── 01Function_validations.py            # @validate_call, StrictInt, PositiveInt, StrictFloat
│   ├── 02Class_validations.py               # BaseModel, List, Literal, Optional
│   ├── 03Field_validation.py                # Field constraints (ge, le, min_length, max_length)
│   ├── 04Field_and_model_validations.py     # @field_validator and @model_validator
│   ├── 05Computed.py                        # @computed_field with @property
│   ├── 06Annotated.py                       # Reusable constraints with typing.Annotated
│   ├── 07Serialization_&_Deserialization.py # model_validate() and model_dump()
│   └── 08Settings.py                        # BaseSettings and SettingsConfigDict (.env)
├── .gitignore
└── README.md
```

---

## Topics Covered

| # | Topic | Notes & Code | Key Tools |
|---|-------|--------------|-----------|
| 0 | What is Pydantic & setup | [Notes](./01Notes/main.md) | `pip install pydantic pydantic-settings` |
| 1 | Function validation | [`01Function_validations.py`](./02code/01Function_validations.py) | `@validate_call`, `StrictInt`, `PositiveInt`, `StrictFloat` |
| 2 | Class validation & typing | [`02Class_validations.py`](./02code/02Class_validations.py) | `BaseModel`, `List`, `Literal`, `Optional` |
| 3 | Field validation | [`03Field_validation.py`](./02code/03Field_validation.py) | `Field(..., ge, le, min_length, max_length, description)` |
| 4 | Custom validators | [`04Field_and_model_validations.py`](./02code/04Field_and_model_validations.py) | `@field_validator`, `@model_validator` |
| 5 | Computed fields | [`05Computed.py`](./02code/05Computed.py) | `@computed_field`, `@property` |
| 6 | `Annotated` types | [`06Annotated.py`](./02code/06Annotated.py) | `Annotated[type, Field(...)]` |
| 7 | Serialization & deserialization | [`07Serialization_&_Deserialization.py`](./02code/07Serialization_&_Deserialization.py) | `model_validate()`, `model_dump()` |
| 8 | Settings management | [`08Settings.py`](./02code/08Settings.py) | `BaseSettings`, `SettingsConfigDict` |

See [`01Notes/main.md`](./01Notes/main.md) for explanations, real outputs, error examples, code-improvement notes, and a quick-reference cheat sheet.

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kedarsutar-git/Pydantic-Notes.git
cd Pydantic-Notes
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
```

Activate it:

- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **Windows (CMD):** `.venv\Scripts\activate.bat`
- **macOS / Linux:** `source .venv/bin/activate`

Install the required packages (tested with `pydantic 2.14` and `pydantic-settings 2.16`):

```bash
pip install pydantic pydantic-settings
```

### 3. Run the examples

Move into `02code/` and run any script:

```bash
cd 02code
python 01Function_validations.py
```

Notes for specific scripts:

- **`02Class_validations.py`** intentionally omits the required `is_active` field in its second `User` example to demonstrate a Pydantic `ValidationError`.
- **`07Serialization_&_Deserialization.py`** contains `&` in the filename, so quote it in your shell:
  ```bash
  python "07Serialization_&_Deserialization.py"
  ```
- **`08Settings.py`** loads a `.env` file relative to the current working directory, so run it from inside `02code/` after creating `02code/.env`:
  ```env
  API_KEY=your-api-key
  DB_USER_NAME=your-db-user
  DB_PASSWORD=your-db-password
  ```
  `02code/.env` is already listed in `.gitignore` so local secrets are not committed.

---

## Pydantic v2 Quick Note

All examples and notes target **Pydantic v2**. If you are coming from Pydantic v1:

| Pydantic v1 | Pydantic v2 |
|-------------|-------------|
| `@validator` | `@field_validator` |
| `@root_validator` | `@model_validator` |
| `.dict()` | `.model_dump()` |
| `.parse_obj()` | `.model_validate()` |
| `class Config` | `model_config = ...` |
