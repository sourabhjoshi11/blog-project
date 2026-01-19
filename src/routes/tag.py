from fastapi import APIRouter,Depends,HTTPException,Request
from src import models,schema
from src.database import get_db
from sqlalchemy.orm import Session
from src.auth import generate_jwt,get_current_user

router=APIRouter()

@router.post("/tag")
def tag(
    post_id:int,
    tag_data:schema.Tag,
    request:Request,
    user:models.User=Depends(get_current_user),
    db:Session=Depends(get_db)
):

    new_tag=models.Tag(tag=tag_data.tag,post_id=post_id)

    db.add(new_tag)
    db.commit()

    return "tag added"