from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import Book as BookModel
from pydantic import BaseModel

router = APIRouter(
    prefix="/book",
    tags=["Book"],
    responses={404: {"message": "Not found"}}
)

# --- 1. แยก Pydantic Schemas ---

# สำหรับใช้รับข้อมูลตอน POST และ PUT (ไม่ต้องมี id เพราะ database สร้างให้)
class BookCreate(BaseModel):
    title: str
    price: float

    class Config:
        from_attributes = True

# สำหรับใช้ส่งข้อมูลกลับไปให้ Frontend (ต้องมี id เพื่อให้ปุ่มลบทำงานได้)
class BookRead(BookCreate):
    id: int

# --- 2. API Routes ---

# [GET ALL] ดึงข้อมูลทั้งหมด
@router.get("/", response_model=List[BookRead])
async def get_books(db: Session = Depends(get_db)):
    books = db.query(BookModel).all()
    return books

# [GET ONE] ดึงข้อมูลเล่มเดียว
@router.get("/{book_id}", response_model=BookRead)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# [POST] สร้างหนังสือใหม่ (รับ BookCreate)
@router.post("/", response_model=BookRead)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = BookModel(title=book.title, price=book.price)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

# [PUT] แก้ไขข้อมูลหนังสือ (รับ BookCreate)
@router.put("/{book_id}", response_model=BookRead)
async def edit_book(book_id: int, book_update: BookCreate, db: Session = Depends(get_db)):
    book_query = db.query(BookModel).filter(BookModel.id == book_id)
    book = book_query.first()
    
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    book_query.update(book_update.model_dump(), synchronize_session=False)
    db.commit()
    return book_query.first()

# [DELETE] ลบหนังสือ (ตัวปัญหาที่หายไป)
@router.delete("/{book_id}")
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()
    
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(book)
    db.commit()
    return {"message": f"Deleted book id {book_id} successfully"}