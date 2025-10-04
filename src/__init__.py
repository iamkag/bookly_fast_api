from fastapi import FastAPI
from src.books.routes import book_router
from src.auth.routers import auth_router
from src.db.main import init_db
from contextlib import asynccontextmanager

@asynccontextmanager
async def life_span(app: FastAPI):
    print("Server starting up...")
    await init_db()
    yield
    print("Server shutting down...")

version = "v1"
app = FastAPI(
    title="Book Management API",
    description="A simple API to manage a collection of books.",
    version=version,
    lifespan=life_span
)

app.include_router(book_router, prefix=f"/api/{version}/books", tags=["Books"])
app.include_router(auth_router, prefix=f"/api/{version}/auth", tags=["Authentication"])