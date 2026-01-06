from fastapi import FastAPI
from .routers import book, user, file
from fastapi.middleware.cors import CORSMiddleware

# --- เพิ่มส่วนนี้เพื่อเชื่อมฐานข้อมูล ---
from .database import engine 
from . import models 

# สั่งให้สร้างตารางในฐานข้อมูล (ถ้ายังไม่มี)
models.Base.metadata.create_all(bind=engine)
# ----------------------------------

app = FastAPI()

app.include_router(book.router)
app.include_router(user.router)
app.include_router(file.router)

origins = [
    "http://localhost:8080",
    "http://localhost:3000",
    "http://localhost:3001"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Hello World"}