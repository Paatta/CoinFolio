from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from app.error_handler import register_error_handlers
from flask_migrate import Migrate

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS

    # Configure the app
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///coinfolio.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from app.routes import register_routes
    register_routes(app)
    register_error_handlers(app)

    return app