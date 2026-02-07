import requests
from app.exceptions import ServiceUnavailableException


class CoinGeckoService:
    BASE_URL = "https://api.coingecko.com/api/v3"

    @staticmethod
    def get_prices(crypto_ids: list[str], currency: str = "usd") -> dict:
        if not crypto_ids:
            return {}

        try:
            response = requests.get(
                f"{CoinGeckoService.BASE_URL}/simple/price",
                params={
                    "ids": ",".join(crypto_ids),
                    "vs_currencies": currency
                },
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.RequestException as e:
            raise ServiceUnavailableException(
                "Failed to fetch prices from CoinGecko"
            ) from e