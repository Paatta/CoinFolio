from app import db

class Portfolio(db.Model):
    __tablename__ = "portfolios"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    holdings = db.relationship(
        "PortfolioHolding",
        back_populates="portfolio",
        cascade="all, delete-orphan"
    )