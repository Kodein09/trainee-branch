from pydantic import EmailStr
from fastapi import HTTPException, status

from ..core.security import UserSecurity
from ..repository.auth_repository import UserRepository


class UserService:
    @classmethod
    def create_user(cls, name: str, email: EmailStr, password: str) -> tuple:
        if UserRepository.get_user_by_email(email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )

        hashed_password = UserSecurity.hash_password(password)
        user_data = UserRepository.add_user(name, email, hashed_password)
        user_id = user_data["user_id"]
        return user_id, f"User with id {user_id} successfully created"

    @staticmethod
    def authenticate_user(email: EmailStr, password: str) -> dict:
        user = UserRepository.get_user_by_email(email)
        if not user:
            return {"success": False, "message": "User not found"}

        is_valid = UserSecurity.verify_hash(password, user["hashed_password"])
        if not is_valid:
            return {"success": False, "message": "Invalid password"}

        return {
            "success": True,
            "user_id": user["user_id"],
            "username": user["username"]
        }

