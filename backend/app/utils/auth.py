from flask_jwt_extended import get_jwt
from app.services.user_service import UserService


def get_current_user():
    claims = get_jwt()
    return UserService.get_or_create_from_jwt(claims)