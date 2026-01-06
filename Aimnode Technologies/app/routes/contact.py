"""Contact form routes."""

from flask import Blueprint, request, jsonify

contact_bp = Blueprint('contact', __name__)


@contact_bp.route('/', methods=['POST'])
def submit_contact():
    """Handle contact form submission."""
    data = request.get_json()
    
    # Validate required fields
    required = ['name', 'email', 'message']
    for field in required:
        if not data.get(field):
            return jsonify({
                'success': False,
                'error': f'{field} is required'
            }), 400
    
    # Here you would typically:
    # 1. Save to database
    # 2. Send email notification
    # 3. Add to CRM
    
    return jsonify({
        'success': True,
        'message': 'Thank you! We will contact you soon.'
    })
