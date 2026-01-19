from pydantic import BaseModel
from sqlalchemy import Integer

class Register(BaseModel):
    email:str
    password:str

class Login(BaseModel):
    email:str
    password:str


class Post(BaseModel):
    post:str

class Comment(BaseModel):
    comment:str

class Tag(BaseModel):
    tag:str