import requests
from app import create_app, db
from app.models.cryptocurrency import Cryptocurrency

COINGECKO_URL = "https://api.coingecko.com/api/v3/coins/markets"


def fetch_top_cryptos(limit: int = 150):
    response = requests.get(
        COINGECKO_URL,
        params={
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": limit,
            "page": 1
        },
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def seed_cryptos(limit: int = 150):
    coins = fetch_top_cryptos(limit)

    created = 0
    updated = 0

    for coin in coins:
        crypto = Cryptocurrency.query.filter_by(
            coingecko_id=coin["id"]
        ).first()

        if crypto:
            crypto.symbol = coin["symbol"].upper()
            crypto.name = coin["name"]
            updated += 1
        else:
            db.session.add(
                Cryptocurrency(
                    symbol=coin["symbol"].upper(),
                    name=coin["name"],
                    coingecko_id=coin["id"],
                )
            )
            created += 1

    db.session.commit()

    print(f"✅ Seed complete — created={created}, updated={updated}")


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        seed_cryptos()