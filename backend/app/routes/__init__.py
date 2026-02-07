from flask import Blueprint

# Initialize blueprints
def register_routes(app):
    
    from app.routes.portfolio_routes import portfolio_bp
    app.register_blueprint(portfolio_bp)

    from app.routes.watchlist_routes import watchlist_bp
    app.register_blueprint(watchlist_bp)
    