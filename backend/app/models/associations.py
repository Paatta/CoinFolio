from app import db

# Association table for User and Cryptocurrency
user_crypto_watchlist = db.Table(
    "user_crypto_watchlist",
    db.Column("user_id", db.Integer, db.ForeignKey("users.id"), primary_key=True),
    db.Column("crypto_id", db.Integer, db.ForeignKey("cryptocurrencies.id"), primary_key=True)
)