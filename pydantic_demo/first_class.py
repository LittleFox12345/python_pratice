from pydantic import BaseModel, EmailStr, field_validator
from dataclasses import  dataclass

class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    @field_validator("account_id")
    def validate_account_id(cls, value):
        # 验证 account_id是否是正数
        if value <= 0:
            raise ValueError(f"account_id must be positive: {value}")
        return value


user = User(name="jack", email="jack@gmail.com", account_id="1")
print(f"user instance json is {user.model_dump_json(exclude={'account_id'})}")


# user = User(name="jack", email="jack@pixelgmail.io", account_id=123)
# jack_user_json = user.model_dump_json()
# print(f"the user jack instance's json is: {jack_user_json}")
# print(f"user name is: {user.name}")
# print(f"user email is: {user.email}")
# print(f"user account_id is: {user.account_id}")
#
#
#
# user_data = {
#     "name": "mike",
#     "email": "mike@pixelgmail.io",
#     "account_id": 124
# }
#
# user = User(**user_data)
# mike_user_json = user.model_dump_json()
# print(f"the user mike instance's json is: {mike_user_json}")



