from app import db

class Cryptocurrency(db.Model):
    __tablename__ = "cryptocurrencies"

    id = db.Column(db.Integer, primary_key=True)
    symbol = db.Column(db.String(10), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    coingecko_id = db.Column(db.String(100), unique=True, nullable=False)

    def __repr__(self):
        return f"<Crypto {self.symbol}>"
    
