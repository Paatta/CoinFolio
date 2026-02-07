from app import db

class PortfolioHolding(db.Model):
    __tablename__ = "portfolio_holdings"

    id = db.Column(db.Integer, primary_key=True)

    portfolio_id = db.Column(
        db.Integer,
        db.ForeignKey("portfolios.id"),
        nullable=False
    )

    crypto_id = db.Column(
        db.Integer,
        db.ForeignKey("cryptocurrencies.id"),
        nullable=False
    )

    amount = db.Column(db.Float, nullable=False)

    portfolio = db.relationship("Portfolio", back_populates="holdings")
    cryptocurrency = db.relationship("Cryptocurrency")