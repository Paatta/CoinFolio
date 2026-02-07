from app.dao.watchlist_dao import WatchlistDAO
from app.dao.cryptocurrency_dao import CryptocurrencyDAO
from app.services.coingecko_service import CoinGeckoService
from app.exceptions import ConflictException, NotFoundException


class WatchlistService:

    @staticmethod
    def get_watchlist(user):
        cryptos = WatchlistDAO.get_watchlist(user)

        prices = CoinGeckoService.get_prices(
            [c.coingecko_id for c in cryptos]
        )

        return [
            {
                "id": c.id,
                "symbol": c.symbol,
                "name": c.name,
                "price_usd": prices.get(c.coingecko_id, {}).get("usd")
            }
            for c in cryptos
        ]

    @staticmethod
    def add_crypto(user, crypto_id: int):
        crypto = CryptocurrencyDAO.get_by_id(crypto_id)
        if not crypto:
            raise NotFoundException("Cryptocurrency not found")

        if WatchlistDAO.is_in_watchlist(user, crypto):
            raise ConflictException("Already in watchlist")

        WatchlistDAO.add(user, crypto)

    @staticmethod
    def remove_crypto(user, crypto_id: int):
        crypto = CryptocurrencyDAO.get_by_id(crypto_id)
        if not crypto:
            raise NotFoundException("Cryptocurrency not found")

        if not WatchlistDAO.is_in_watchlist(user, crypto):
            raise NotFoundException("Not in watchlist")

        WatchlistDAO.remove(user, crypto)