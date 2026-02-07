from app import db
from app.models.portfolio_holding import PortfolioHolding


class HoldingDAO:

    @staticmethod
    def get_by_portfolio_and_crypto(portfolio_id: int, crypto_id: int):
        return PortfolioHolding.query.filter_by(
            portfolio_id=portfolio_id,
            crypto_id=crypto_id
        ).first()

    @staticmethod
    def get_all_by_portfolio(portfolio):
        return portfolio.holdings

    @staticmethod
    def create(portfolio_id: int, crypto_id: int, amount: float):
        holding = PortfolioHolding(
            portfolio_id=portfolio_id,
            crypto_id=crypto_id,
            amount=amount
        )
        db.session.add(holding)
        db.session.commit()
        return holding

    @staticmethod
    def update_amount(holding, amount: float):
        holding.amount += amount
        db.session.commit()

    @staticmethod
    def delete(holding):
        db.session.delete(holding)
        db.session.commit()