from app import db
from app.models.portfolio import Portfolio


class PortfolioDAO:

    # ---------- READ ----------

    @staticmethod
    def get_by_id_and_user(portfolio_id: int, user_id: int) -> Portfolio | None:
        return Portfolio.query.filter_by(
            id=portfolio_id,
            user_id=user_id
        ).first()

    @staticmethod
    def get_all_by_user(user_id: int) -> list[Portfolio]:
        return Portfolio.query.filter_by(user_id=user_id).all()

    # ---------- CREATE ----------

    @staticmethod
    def create(user_id: int, name: str) -> Portfolio:
        portfolio = Portfolio(user_id=user_id, name=name)
        db.session.add(portfolio)
        db.session.commit()
        return portfolio

    # ---------- UPDATE ----------

    @staticmethod
    def rename(portfolio: Portfolio, new_name: str) -> None:
        portfolio.name = new_name
        db.session.commit()

    # ---------- DELETE ----------

    @staticmethod
    def delete(portfolio: Portfolio) -> None:
        db.session.delete(portfolio)
        db.session.commit()