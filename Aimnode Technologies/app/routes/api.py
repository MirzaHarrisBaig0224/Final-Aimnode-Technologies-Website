"""API routes blueprint."""

from flask import Blueprint, jsonify, request

api_bp = Blueprint('api', __name__)


@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'message': 'Aimnode API is running'
    })


@api_bp.route('/projects', methods=['GET'])
def get_projects():
    """Get all projects."""
    projects = [
        {
            'id': 1,
            'title': 'LOGO',
            'category': 'Branding',
            'description': 'Creative logo design solutions'
        },
        {
            'id': 2,
            'title': 'MOBILE APP',
            'category': 'Development',
            'description': 'Native and cross-platform applications'
        },
        {
            'id': 3,
            'title': 'UI-UX',
            'category': 'Design',
            'description': 'User-centered design experiences'
        }
    ]
    return jsonify({'projects': projects})


@api_bp.route('/blog', methods=['GET'])
def get_blog_posts():
    """Get blog posts."""
    posts = [
        {
            'id': 1,
            'title': 'The Future of Web Development',
            'excerpt': 'Explore emerging trends...',
            'date': '2024-01-15'
        }
    ]
    return jsonify({'posts': posts})


