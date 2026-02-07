from app import db
from app.models.user import User


class UserDAO:

    @staticmethod
    def get_by_azure_oid(azure_oid: str) -> User | None:
        return User.query.filter_by(azure_oid=azure_oid).first()

    @staticmethod
    def create(azure_oid: str, email: str, name: str | None = None) -> User:
        user = User(
            azure_oid=azure_oid,
            email=email,
            name=name
        )
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def get_or_create(azure_oid: str, email: str, name: str | None = None) -> User:
        user = UserDAO.get_by_azure_oid(azure_oid)
        if user:
            return user
        return UserDAO.create(azure_oid, email, name)

    @staticmethod
    def save(user: User) -> None:
        db.session.add(user)
        db.session.commit()