from fastapi import APIRouter ,Depends,HTTPException,Request

from src import models,schema

from src.database import get_db
from sqlalchemy.orm import Session
from src.auth import generate_jwt,get_current_user

router=APIRouter()

@router.post("/post")
def post(
    post_data:schema.Post,
    request:Request,
    user:models.User=Depends(get_current_user),
    db:Session=Depends(get_db)
):

    new_post=models.Post(post=post_data.post,author_id=user.id)
    
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return "Post Created Successfully"


