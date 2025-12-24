#  2025-12-21 Pydantic基础知识
> Pydantic is data validation library in Python.
>> benfits:
>> 1. IDE type Hints
>> 2. Data validation
>> 3. Json serialization

## 1.基础例子
```python
from pydantic import BaseModel, EmailStr

# using pydantic
class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int 
```

## 2. pydantic vs dataclasses
![pydantic_vs_dataclasses](img/pydantic_vs_dataclasses.png)
