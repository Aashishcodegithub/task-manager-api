# pyrefly: ignore [missing-import]
from pydantic import BaseModel
class TaskCreate(BaseModel):
    title: str
    description:str

class TaskResponse(BaseModel):
    id:int
    title:str
    description:str
    status:str
    user_id:int
    class Config:
        from_attributes=True
    
class UserBase(BaseModel):
    username:str
    email:str
class UserCreate(UserBase):
    password:str
class UserResponse(UserBase):
    id:int
    class Config:
        from_attributes=True
    