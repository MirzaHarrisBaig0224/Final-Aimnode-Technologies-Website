#!/usr/bin/env python3
"""
Aimnode Technologies - Flask Application
=========================================
A complete Flask web application with all routes, templates, and static assets.

To run this application:
1. Install dependencies: pip install -r requirements.txt
2. Run: python app.py
3. Visit: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
from datetime import datetime
import os
import smtplib
from email.mime.text import MIMEText

# SMTP Settings
MY_EMAIL = os.environ.get('SMTP_EMAIL', 'harrismohsin9@gmail.com')
APP_PASSWORD = os.environ.get('SMTP_PASSWORD', 'zbwbtxrlfwiwynbu')  # Gmail App Password
SMTP_SERVER = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 587))

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'aimnode-secret-key-change-in-production')

# Enable CORS for API endpoints
CORS(app, resources={r"/api/*": {"origins": "*"}})

# =============================================================================
# CONFIGURATION
# =============================================================================

app.config.update(
    DEBUG=os.environ.get('FLASK_DEBUG', True),
    MAIL_SERVER=os.environ.get('MAIL_SERVER', 'smtp.gmail.com'),
    MAIL_PORT=int(os.environ.get('MAIL_PORT', 587)),
)

# =============================================================================
# DATA (In production, this would come from a database)
# =============================================================================

PROJECTS = [
    {"id": 1, "title": "LOGO", "category": "Branding", "description": "Creative logo design solutions", "image": "logo-project.jpg"},
    {"id": 2, "title": "FLYER", "category": "Print", "description": "Eye-catching flyer designs", "image": "flyer-project.jpg"},
    {"id": 3, "title": "MOBILE APP", "category": "Development", "description": "Native and cross-platform apps", "image": "mobile-project.jpg"},
    {"id": 4, "title": "UI-UX", "category": "Design", "description": "User-centered design experiences", "image": "uiux-project.jpg"},
    {"id": 5, "title": "LABEL DESIGN", "category": "Packaging", "description": "Product label and packaging", "image": "label-project.jpg"},
    {"id": 6, "title": "BUSINESS CARD", "category": "Print", "description": "Professional business cards", "image": "card-project.jpg"},
]

BLOG_POSTS = [
    {
        "id": 1,
        "title": "The Future of Web Development in 2024",
        "excerpt": "Explore the latest trends shaping the future of web development and how they impact businesses.",
        "content": "Full article content here...",
        "date": "January 15, 2024",
        "category": "Technology",
        "author": "Aimnode Team",
        "image": "blog-1.jpg"
    },
    {
        "id": 2,
        "title": "Creating Immersive User Experiences",
        "excerpt": "Learn how to craft digital experiences that captivate your audience and drive engagement.",
        "content": "Full article content here...",
        "date": "January 10, 2024",
        "category": "Design",
        "author": "Aimnode Team",
        "image": "blog-2.jpg"
    },
    {
        "id": 3,
        "title": "AI in Modern Business",
        "excerpt": "Discover how artificial intelligence is transforming industries and creating new opportunities.",
        "content": "Full article content here...",
        "date": "January 05, 2024",
        "category": "Innovation",
        "author": "Aimnode Team",
        "image": "blog-3.jpg"
    },
]

TESTIMONIALS = [
    {
        "id": 1,
        "name": "Jashoa Albert",
        "role": "CEO, TechCorp",
        "content": "Working with Aimnode Technologies was an incredible experience. They understood our vision perfectly and delivered a product that exceeded all our expectations.",
        "rating": 5,
        "image": "client-1.jpg"
    },
    {
        "id": 2,
        "name": "Sarah Mitchell",
        "role": "Founder, StartupXYZ",
        "content": "The team at Aimnode brought our ideas to life with precision and creativity. Highly recommended!",
        "rating": 5,
        "image": "client-2.jpg"
    },
]

SERVICES = [
    {"id": 1, "title": "Web Development", "description": "Custom websites and web applications built with modern technologies.", "icon": "code"},
    {"id": 2, "title": "UI/UX Design", "description": "User-centered design that creates engaging digital experiences.", "icon": "palette"},
    {"id": 3, "title": "Mobile Apps", "description": "Native and cross-platform mobile applications.", "icon": "smartphone"},
    {"id": 4, "title": "Branding", "description": "Complete brand identity and visual design services.", "icon": "star"},
]

def send_email(to, subject, body):
    msg = MIMEText(body)
    msg['From'] = MY_EMAIL
    msg['To'] = to
    msg['Subject'] = subject

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(MY_EMAIL, APP_PASSWORD)
        server.sendmail(MY_EMAIL, to, msg.as_string())
        print(f"[✓] Email sent to {to} - {subject}")


# =============================================================================
# PAGE ROUTES
# =============================================================================

@app.route('/')
def index():
    """Home page with all sections."""
    return render_template('index.html',
        projects=PROJECTS,
        blog_posts=BLOG_POSTS[:3],
        testimonials=TESTIMONIALS,
        services=SERVICES,
        year=datetime.now().year
    )

@app.route('/about')
def about():
    """About page."""
    return render_template('about.html', year=datetime.now().year)

@app.route('/services')
def services():
    """Services page."""
    return render_template('services.html', services=SERVICES, year=datetime.now().year)

@app.route('/works')
def works():
    """Portfolio/Works page."""
    return render_template('works.html', projects=PROJECTS, year=datetime.now().year)

@app.route('/works/<int:project_id>')
def work_detail(project_id):
    """Single project detail page."""
    project = next((p for p in PROJECTS if p['id'] == project_id), None)
    if not project:
        return render_template('404.html'), 404
    return render_template('work_detail.html', project=project, year=datetime.now().year)

@app.route('/blog')
def blog():
    """Blog listing page."""
    return render_template('blog.html', posts=BLOG_POSTS, year=datetime.now().year)

@app.route('/blog/<int:post_id>')
def blog_post(post_id):
    """Single blog post page."""
    post = next((p for p in BLOG_POSTS if p['id'] == post_id), None)
    if not post:
        return render_template('404.html'), 404
    return render_template('blog_post.html', post=post, year=datetime.now().year)

@app.route('/contact')
def contact():
    """Contact page."""
    return render_template('contact.html', year=datetime.now().year)

# =============================================================================
# API ROUTES
# =============================================================================

@app.route('/api/health', methods=['GET'])
def api_health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'message': 'Aimnode API is running',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/projects', methods=['GET'])
def api_projects():
    """Get all projects."""
    return jsonify({'success': True, 'projects': PROJECTS})

@app.route('/api/projects/<int:project_id>', methods=['GET'])
def api_project(project_id):
    """Get single project."""
    project = next((p for p in PROJECTS if p['id'] == project_id), None)
    if not project:
        return jsonify({'success': False, 'error': 'Project not found'}), 404
    return jsonify({'success': True, 'project': project})

@app.route('/api/blog', methods=['GET'])
def api_blog():
    """Get all blog posts."""
    return jsonify({'success': True, 'posts': BLOG_POSTS})

@app.route('/api/blog/<int:post_id>', methods=['GET'])
def api_blog_post(post_id):
    """Get single blog post."""
    post = next((p for p in BLOG_POSTS if p['id'] == post_id), None)
    if not post:
        return jsonify({'success': False, 'error': 'Post not found'}), 404
    return jsonify({'success': True, 'post': post})

@app.route('/api/contact', methods=['POST'])
def api_contact():
    """Handle contact form submission and send email to my inbox."""
    data = request.get_json()

    # Validate required fields
    for field in ['name', 'email', 'message']:
        if not data.get(field):
            return jsonify({'success': False, 'error': f'{field.capitalize()} is required'}), 400

    name = data['name']
    sender_email = data['email']
    message = data['message']
    subject = data.get('subject', 'New Contact Form Message')

    # Compose email body
    body = f"""
You received a new message from your website contact form:

Name: {name}
Email: {sender_email}
Message:
{message}
"""

    try:
        send_email(MY_EMAIL, subject, body)  # Send to your email
        return jsonify({'success': True, 'message': 'Thank you! Your message has been sent.'})
    except Exception as e:
        print("Error sending email:", e)
        return jsonify({'success': False, 'error': 'Failed to send message. Please try again later.'}), 500


@app.route('/api/newsletter', methods=['POST'])
def api_newsletter():
    """Handle newsletter subscription."""
    data = request.get_json()
    email = data.get('email', '')
    
    if not email or '@' not in email:
        return jsonify({
            'success': False,
            'error': 'Valid email is required'
        }), 400
    
    # In production, add to mailing list
    print(f"Newsletter subscription: {email}")
    
    return jsonify({
        'success': True,
        'message': 'Successfully subscribed to our newsletter!'
    })

# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors."""
    return render_template('404.html', year=datetime.now().year), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors."""
    return render_template('500.html', year=datetime.now().year), 500

# =============================================================================
# TEMPLATE FILTERS
# =============================================================================

@app.template_filter('datetime')
def format_datetime(value, format='%B %d, %Y'):
    """Format datetime for templates."""
    if isinstance(value, str):
        return value
    return value.strftime(format)

# =============================================================================
# CONTEXT PROCESSORS
# =============================================================================

@app.context_processor
def inject_globals():
    """Inject global variables into all templates."""
    return {
        'site_name': 'Aimnode Technologies',
        'site_tagline': 'Digital Innovation & Creative Solutions',
        'current_year': datetime.now().year
    }

# =============================================================================
# RUN APPLICATION
# =============================================================================

if __name__ == '__main__':
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║     🚀 AIMNODE TECHNOLOGIES - Flask Application 🚀        ║
    ║                                                           ║
    ║     Server running at: http://localhost:5000              ║
    ║     API Health Check: http://localhost:5000/api/health    ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)
