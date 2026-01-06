"""Flask application factory."""

from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name='development'):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(f'app.config.{config_name.capitalize()}Config')
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, origins=[app.config.get('FRONTEND_URL', '*')])
    
    # Register blueprints
    from app.routes.api import api_bp
    from app.routes.contact import contact_bp
    
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(contact_bp, url_prefix='/api/contact')
    
    return app
