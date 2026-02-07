from app.models.cryptocurrency import Cryptocurrency


class CryptocurrencyDAO:
    """
    DAO responsible ONLY for Cryptocurrency persistence.
    No business logic. No services. No HTTP.
    """

    @staticmethod
    def get_by_id(crypto_id: int) -> Cryptocurrency | None:
        """
        Fetch a cryptocurrency by internal DB ID.
        """
        return Cryptocurrency.query.get(crypto_id)

    @staticmethod
    def get_by_symbol(symbol: str) -> Cryptocurrency | None:
        """
        Fetch a cryptocurrency by symbol (BTC, ETH, etc).
        """
        return Cryptocurrency.query.filter_by(
            symbol=symbol.upper()
        ).first()

    @staticmethod
    def get_by_coingecko_id(coingecko_id: str) -> Cryptocurrency | None:
        """
        Fetch a cryptocurrency by CoinGecko ID (bitcoin, ethereum).
        """
        return Cryptocurrency.query.filter_by(
            coingecko_id=coingecko_id
        ).first()

    @staticmethod
    def get_all() -> list[Cryptocurrency]:
        """
        Fetch all supported cryptocurrencies.
        """
        return Cryptocurrency.query.all()