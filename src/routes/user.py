from fastapi import FastAPI,APIRouter,Depends,HTTPException,Request
from src import models,schema
from src.database import get_db
from sqlalchemy.orm import Session

router=APIRouter()

@router.post("/user")
def user(
    user:schema.User,
    request:Request,
    db:Session=Depends(get_db)
):
    user=models.User(email=user.email,password=user.password)

    db.add(user)
    db.commit()

    return "user added"