from sqlalchemy import Column,String,Integer,DateTime,ForeignKey
from src.database import Base

from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,nullable=False)
    password=Column(String,nullable=False)

class Post(Base):
    __tablename__="posts"
    id=Column(Integer,primary_key=True,index=True)
    author_id=Column(Integer,ForeignKey("users.id"))
    time=Column(DateTime(timezone=True))
    post=Column(String)
    likes=Column(Integer,default=0)

class Comment(Base):
    __tablename__="comments"
    id=Column(Integer,primary_key=True,index=True)
    post_id=Column(Integer,ForeignKey("posts.id"))
    time=Column(DateTime(timezone=True))
    comment=Column(String)

class Tag(Base):
    __tablename__="tags"
    id=Column(Integer,primary_key=True,index=True)
    post_id=Column(Integer,ForeignKey("posts.id"))
    tag=Column(String)

