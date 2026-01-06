"""Routes package."""

from app.routes.api import api_bp
from app.routes.contact import contact_bp

__all__ = ['api_bp', 'contact_bp']
