from fastapi import FastAPI,APIRouter,Depends,HTTPException,Request
from src import models,schema
from src.auth import generate_jwt,get_current_user
from src.database import get_db
from sqlalchemy.orm import Session
from src.routes.post import post

router=APIRouter()

@router.post("/comment/{post_id}")
def comment(
    post_id:int,
    comment_data:schema.Comment,
    request:Request,
    user:models.User=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    post_exists = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post_exists:
        raise HTTPException(status_code=404, detail="Post not found")
    
    new_comment=models.Comment(comment=comment_data.comment,post_id=post_id)

    db.add(new_comment)
    db.commit()

    return "comment added"