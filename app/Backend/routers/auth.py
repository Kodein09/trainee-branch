from fastapi import APIRouter, status, HTTPException

from ..services.auth_service import UserService
from ..schemas.auth_schema import CreateUserSchema, GetUserSchema

router = APIRouter(prefix="/auth", tags=['Authorization'])

@router.post('/registration', status_code=status.HTTP_201_CREATED)
def create_user(user_data: CreateUserSchema) -> dict:
    user_id, message = UserService.create_user(
        name=user_data.name,
        email=user_data.email,
        password=user_data.password
    )
    return {
        "status": 'success',
        "user_id": user_id,
        "message": message
    }

@router.post('/authentication')
def get_user(user_data: GetUserSchema) -> dict:
    result = UserService.authenticate_user(user_data.email, user_data.password)

    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail= result["message"]
        )

    return {
        "status": "success",
        "user_id": result["user_id"],
        "username": result["username"]
    }