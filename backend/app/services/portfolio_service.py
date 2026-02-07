from app.dao.portfolio_dao import PortfolioDAO
from app.dao.holding_dao import HoldingDAO
from app.dao.cryptocurrency_dao import CryptocurrencyDAO 
from app.services.coingecko_service import CoinGeckoService
from app.exceptions import BadRequestException, NotFoundException


class PortfolioService:

    @staticmethod
    def get_portfolio(user, portfolio_id: int):
        portfolio = PortfolioDAO.get_by_id_and_user(
            portfolio_id,
            user.id
        )

        if not portfolio:
            raise NotFoundException("Portfolio not found")

        holdings = HoldingDAO.get_all_by_portfolio(portfolio)

        prices = CoinGeckoService.get_prices([
            h.cryptocurrency.coingecko_id for h in holdings
        ])

        total_value = 0
        items = []

        for h in holdings:
            price = prices.get(
                h.cryptocurrency.coingecko_id, {}
            ).get("usd", 0)

            value = h.amount * price
            total_value += value

            items.append({
                "crypto_id": h.crypto_id,
                "symbol": h.cryptocurrency.symbol,
                "amount": h.amount,
                "price_usd": price,
                "value_usd": value
            })

        return {
            "portfolio_id": portfolio.id,
            "portfolio_name": portfolio.name,
            "total_value_usd": total_value,
            "holdings": items
        }

    @staticmethod
    def create_portfolio(user, name: str):
        if not name:
            raise BadRequestException("Portfolio name is required")

        return PortfolioDAO.create(user.id, name)

    @staticmethod
    def delete_portfolio(user, portfolio_id: int):
        portfolio = PortfolioDAO.get_by_id_and_user(
            portfolio_id,
            user.id
        )

        if not portfolio:
            raise NotFoundException("Portfolio not found")

        PortfolioDAO.delete(portfolio)

    @staticmethod
    def add_holding(user, portfolio_id, crypto_id, amount):

        if amount <= 0:
            raise BadRequestException("Amount must be positive")

        portfolio = PortfolioDAO.get_by_id_and_user(
            portfolio_id,
            user.id
        )
        if not portfolio:
            raise NotFoundException("Portfolio not found")

        crypto = CryptocurrencyDAO.get_by_id(crypto_id)
        if not crypto:
            raise NotFoundException("Cryptocurrency not found")

        holding = HoldingDAO.get_by_portfolio_and_crypto(
            portfolio.id,
            crypto.id
        )

        if holding:
            HoldingDAO.update_amount(holding, amount)
        else:
            HoldingDAO.create(portfolio.id, crypto.id, amount)

    @staticmethod
    def get_all_portfolios(user):
        portfolios = PortfolioDAO.get_all_by_user(user.id)
        return [
            {
                "id": p.id,
                "name": p.name
            }
            for p in portfolios
        ]