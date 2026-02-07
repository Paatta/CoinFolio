from app import db
from datetime import datetime
from app.models.associations import user_crypto_watchlist


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    # Azure Entra ID identity
    azure_oid = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=True)

    # Metadata
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # One-to-many: User → Portfolios
    portfolios = db.relationship(
        "Portfolio",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    # Many-to-many: User → Watchlist → Cryptocurrency
    watchlist = db.relationship(
        "Cryptocurrency",
        secondary=user_crypto_watchlist,
        backref="watchlisted_by"
    )

    def __repr__(self):
        return f"<User {self.email}>"