from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from src.books.schemas import BookCreate, BookUpdate, Book
from src.db.main import get_session
from src.books.services import BookService

book_router = APIRouter()
book_service = BookService()

@book_router.get("/", response_model=List[Book])
async def get_all_books(session:AsyncSession = Depends(get_session)) -> List[Book]:
    books= await book_service.get_all_books(session) # await tells Python: “pause here until this coroutine is finished, then give me its result.”
    return books

@book_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Book)
async def create_book(book_data: BookCreate, session:AsyncSession = Depends(get_session)) -> dict:
    print("Creating a new book with the following data:", book_data)
    new_book = await book_service.create_book(book_data, session)
    return new_book

@book_router.get("/{book_id}")
async def get_book(book_uid: str, session:AsyncSession = Depends(get_session)):
    book = await book_service.get_book_by_uid(book_uid, session)
    if book:
        return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@book_router.put("/{book_uid}", response_model=Book)
async def update_book(book_uid: str, book_update_data: BookUpdate, session:AsyncSession = Depends(get_session)) -> dict:
    update_book = await book_service.update_book(book_uid, book_update_data, session)
    if update_book:
        return update_book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@book_router.delete("/{book_uid}")
async def delete_book(book_uid: str, session:AsyncSession = Depends(get_session)) -> dict:
    deleted_book = await book_service.delete_book(book_uid, session)
    if delete_book:
        return {"message": "Book deleted", "book": {"uid": str(deleted_book.uid), "title": deleted_book.title}}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")