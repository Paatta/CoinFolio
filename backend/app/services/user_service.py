from app.dao.user_dao import UserDAO
from app.exceptions import UnauthorizedException


class UserService:

    @staticmethod
    def get_or_create_from_jwt(claims):
        azure_oid = claims.get("oid")

        if not azure_oid:
            raise UnauthorizedException("Invalid authentication token")

        user = UserDAO.get_or_create(
            azure_oid=azure_oid,
            email=claims.get("preferred_username"),
            name=claims.get("name")
        )

        if not user.active:
            raise UnauthorizedException("User account inactive")

        return user