# Aimnode Technologies - Flask Backend

A complete Flask web application with all routes, templates, static assets, and API endpoints.

## 📁 Project Structure

```
flask-setup/
├── app.py                  # Main Flask application with all routes
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── README.md              # This file
│
├── templates/             # Jinja2 HTML templates
│   ├── base.html          # Base template with nav/footer
│   ├── index.html         # Home page
│   ├── about.html         # About page
│   ├── services.html      # Services page
│   ├── works.html         # Portfolio page
│   ├── work_detail.html   # Single project page
│   ├── blog.html          # Blog listing page
│   ├── blog_post.html     # Single blog post page
│   ├── contact.html       # Contact page with form
│   ├── 404.html           # Not found error page
│   └── 500.html           # Server error page
│
└── static/                # Static assets
    ├── css/
    │   └── style.css      # Complete CSS stylesheet
    ├── js/
    │   └── main.js        # JavaScript with animations
    └── images/
        └── README.md      # Image placement guide
```

## 🚀 Quick Start

### 1. Create Virtual Environment
```bash
cd flask-setup
python -m venv venv

# Activate on Linux/Mac:
source venv/bin/activate

# Activate on Windows:
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Add Images
Copy images from the React project or add your own:
- `static/images/astronaut-hero.png`
- `static/images/rocket-launch.png`

### 5. Run the Server
```bash
python app.py
```

Visit: **http://localhost:5000**

## 📍 Routes

### Page Routes
| Route | Description |
|-------|-------------|
| `/` | Home page |
| `/about` | About page |
| `/services` | Services page |
| `/works` | Portfolio page |
| `/works/<id>` | Project detail |
| `/blog` | Blog listing |
| `/blog/<id>` | Blog post |
| `/contact` | Contact page |

### API Routes
| Route | Method | Description |
|-------|--------|-------------|
| `/api/health` | GET | Health check |
| `/api/projects` | GET | Get all projects |
| `/api/projects/<id>` | GET | Get single project |
| `/api/blog` | GET | Get all blog posts |
| `/api/blog/<id>` | GET | Get single blog post |
| `/api/contact` | POST | Submit contact form |
| `/api/newsletter` | POST | Subscribe to newsletter |

## 🎨 Features

- ✅ Responsive design with mobile navigation
- ✅ Smooth scroll animations on scroll
- ✅ Glowing cyber/space theme
- ✅ Contact form with API handling
- ✅ SEO-friendly templates
- ✅ Error pages (404, 500)
- ✅ CORS enabled for API

## 🔧 Production Deployment

### Using Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Using Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 📝 Notes

- This Flask setup is **separate** from the React frontend
- For production, use a proper database (PostgreSQL)
- Update `SECRET_KEY` in production
- Configure email settings for contact form notifications

## 🔗 Connecting to React Frontend

Set the API base URL in your React app:
```javascript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';
```

---

Made with 🚀 by Aimnode Technologies
