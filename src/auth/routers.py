from fastapi import APIRouter, Depends, status
from .schemas import UserCreate, UserModel
from .service import UserService
from src.db.main import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

auth_router = APIRouter()
user_service = UserService()

@auth_router.post("/signup", status_code=status.HTTP_201_CREATED)
async def create_user_account(user_data:UserCreate, session: AsyncSession = Depends(get_session)):
    print("Received user data:", user_data)
    email = user_data.email
    user_exists = await user_service.user_exists(email, session)
    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User with this email already exists")
    new_user = await user_service.create_user(user_data, session)
    return new_user