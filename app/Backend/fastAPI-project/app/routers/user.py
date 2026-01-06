from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Import สิ่งที่เราสร้างไว้ก่อนหน้านี้
from ..database import get_db
from ..models import User as UserModel # ใช้ชื่อเล่นเพื่อไม่ให้ซ้ำกับ Pydantic
from pydantic import BaseModel

router = APIRouter(
    prefix="/user",
    tags=["User"],
    responses={404: {"message": "Not found"}}
)

class UserSchema(BaseModel):
    name: str
    age: int

    class Config:
        from_attributes = True


@router.get("/", response_model=List[UserSchema])
async def get_users(db: Session = Depends(get_db)):
    users = db.query(UserModel).all()
    return users

@router.post("/", response_model=List[UserSchema])
async def create_user(user: UserSchema,db: Session = Depends(get_db)):
    new_user = UserModel(name=user.name, age=user.age)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{user_id}", response_model=UserSchema)
async def get_user(user_id: int,db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Uesr not found")
    return user

@router.put("/{user_id}", response_model=List[UserSchema])
async def edit_user(user_id: int, user_update: UserSchema, db: Session = Depends(get_db)):
    user_query = db.query(UserModel).filter(UserModel.id == user_id)
    user = user_query.first()

    if not user:
        raise HTTPException(status_code=404, detail="Uesr not found")
    user_query.update(user_update.model_dump(),synchronize_session=False)
    db.commit()
    return user_query.first()

@router.delete("/{user_id}")
async def edit_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="Uesr not found")
    
    db.delete(user)
    db.commit()
    return {"message": f"Deleted user id {user_id} successfully"}