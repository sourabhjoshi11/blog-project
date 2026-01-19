from fastapi import FastAPI
from src.database import Base,engine
from src import models
from src.routes import auth,post,comment,tag

app=FastAPI()


app.include_router(auth.router)
app.include_router(post.router)
app.include_router(comment.router)
app.include_router(tag.router)
