
from src.books.schemas import BookCreate, BookUpdate
from src.db.models import Book
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select, desc
from datetime import datetime

class BookService:
    async def get_all_books(self, session:AsyncSession):
        statement = select(Book).order_by(Book.created_at.desc())
        results = await session.exec(statement)
        return results.all()
    
    async def get_book_by_uid(self, uid:str, session:AsyncSession):
        statement = select(Book).where(Book.uid == uid)
        results = await session.exec(statement)
        book=  results.first()
        return book if book else None

    async def create_book(self, book_data:BookCreate, session:AsyncSession):
        book_data_dict = book_data.model_dump()
        new_book = Book(**book_data_dict)
        new_book.published_date = datetime.strptime(book_data_dict['published_date'], "%Y-%m-%d")
        session.add(new_book)
        await session.commit()
        #await session.refresh(new_book)
        return new_book

    async def update_book(self, uid:str, book_data:BookUpdate, session:AsyncSession):
        book_to_update = await self.get_book_by_uid(uid, session)
        print("Book to update:", book_to_update)
        if not book_to_update:
            return None
        book_data_dict = book_data.model_dump()
        for key, value in book_data_dict.items():
            setattr(book_to_update, key, value)
        
        await session.commit()
        return book_to_update

    async def delete_book(self, uid:str, session:AsyncSession):
        book_to_delete = await self.get_book_by_uid(uid, session)
        if not book_to_delete:
            return None
        await session.delete(book_to_delete)
        await session.commit()
        return book_to_delete