# Django Portfolio Website

A modern, responsive portfolio website built with Django, MySQL, and Bootstrap 5.

## Features

- **Home Page**: Hero section with featured projects and skills overview
- **Projects Page**: Showcase all your projects with filter options
- **Project Details**: Detailed view of each project with technologies, links, and descriptions
- **About Page**: Comprehensive about section with profile information and skills breakdown
- **Contact Page**: Functional contact form for visitors to reach out
- **Admin Panel**: Easy-to-use Django admin interface for managing content
- **Responsive Design**: Mobile-friendly design that works on all devices
- **Modern UI**: Beautiful gradient backgrounds, smooth animations, and professional styling

## Technology Stack

- **Frontend**: Django Templates, HTML5, CSS3, Bootstrap 5, Font Awesome Icons
- **Backend**: Django 6.0.4
- **Database**: MySQL
- **Python Version**: 3.12.10

## Prerequisites

- Python 3.8+
- MySQL Server
- Virtual Environment (recommended)

## Installation & Setup

### 1. Clone or Navigate to Project Directory

```bash
cd portfolio project
```

### 2. Activate Virtual Environment

```bash
# On Windows
.\venv\Scripts\Activate.ps1

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create MySQL Database

Before running migrations, create the MySQL database:

```sql
CREATE DATABASE portfolio_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Database Configuration (already set in settings.py):
- **Database Name**: portfolio_db
- **User**: root
- **Password**: 1234
- **Host**: localhost
- **Port**: 3306

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### Admin Panel

Access the Django admin panel at: `http://127.0.0.1:8000/admin/`

Login with your superuser credentials.

#### Managing Content

1. **Projects**: Add, edit, or delete projects
   - Title, description, image, technologies used
   - Project URL and GitHub URL
   - Mark as featured to display on home page

2. **Skills**: Manage your skills
   - Skill name and category (Frontend, Backend, Database, Tools, Other)
   - Proficiency level (Beginner, Intermediate, Advanced, Expert)

3. **About**: Configure your profile information
   - Bio and profile image
   - Contact information (email, phone, location)
   - Social media links (GitHub, LinkedIn, Twitter)
   - Resume file upload

4. **Contact**: View and manage contact form submissions
   - Mark messages as read
   - Filter by read/unread status
   - Search by name, email, or subject

### Website Pages

- **Home** (`/`): Landing page with featured projects and skills
- **Projects** (`/projects/`): Gallery of all projects
- **Project Details** (`/projects/<id>/`): Detailed view of a specific project
- **About** (`/about/`): Profile and skills page
- **Contact** (`/contact/`): Contact form and information

## Project Structure

```
portfolio project/
├── portfolio_config/          # Main Django configuration
│   ├── settings.py           # Settings and database configuration
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
├── portfolio/                # Portfolio app
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── urls.py              # App URL configuration
│   ├── admin.py             # Admin interface setup
│   └── migrations/          # Database migrations
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── home.html           # Home page
│   ├── projects.html       # Projects listing
│   ├── project_detail.html # Project details
│   ├── about.html          # About page
│   └── contact.html        # Contact page
├── static/                  # Static files
│   ├── css/                # CSS files
│   └── js/                 # JavaScript files
├── media/                   # User-uploaded files
├── manage.py               # Django management script
└── requirements.txt        # Python dependencies
```

## Database Models

### Project
- title (CharField)
- description (TextField)
- image (ImageField)
- technologies (CharField)
- project_url (URLField)
- github_url (URLField)
- created_at (DateTimeField)
- updated_at (DateTimeField)
- is_featured (BooleanField)

### Skill
- name (CharField)
- category (CharField) - Frontend, Backend, Database, Tools, Other
- proficiency (IntegerField) - 1-4 scale

### About
- title (CharField)
- bio (TextField)
- profile_image (ImageField)
- resume (FileField)
- email (EmailField)
- phone (CharField)
- location (CharField)
- github (URLField)
- linkedin (URLField)
- twitter (URLField)

### Contact
- name (CharField)
- email (EmailField)
- subject (CharField)
- message (TextField)
- created_at (DateTimeField)
- is_read (BooleanField)

## Customization

### Change Colors

Colors are defined as CSS variables in `templates/base.html`. Modify the `:root` section in the `<style>` tag:

```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --light-bg: #f7fafc;
    --dark-text: #2d3748;
    --gray-text: #718096;
}
```

### Add New Pages

1. Create a new view in `portfolio/views.py`
2. Add URL pattern in `portfolio/urls.py`
3. Create template in `templates/` directory
4. Update navigation in `templates/base.html`

### Static Files

Place CSS files in `static/css/` and JavaScript files in `static/js/`

For production, run:
```bash
python manage.py collectstatic
```

## Common Commands

```bash
# Create migrations for model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create a new Django app
python manage.py startapp appname

# Open Django shell
python manage.py shell

# Access admin panel
Visit: http://127.0.0.1:8000/admin/

# Run tests
python manage.py test

# Create backup data
python manage.py dumpdata > backup.json

# Load data from backup
python manage.py loaddata backup.json
```

## Deployment

For production deployment:

1. Set `DEBUG = False` in `settings.py`
2. Configure `ALLOWED_HOSTS` with your domain
3. Use a production database (consider AWS RDS, Google Cloud SQL, etc.)
4. Set up proper SECRET_KEY management with environment variables
5. Configure email backend for contact form submissions
6. Use a production-grade web server (Gunicorn, uWSGI)
7. Set up SSL/TLS certificates
8. Collect static files: `python manage.py collectstatic`

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL server is running
- Check database credentials in `portfolio_config/settings.py`
- Verify the database exists

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Permission Errors
- Check file permissions in project directory
- Ensure proper permissions for `media/` directory

### Port Already in Use
```bash
python manage.py runserver 8001
```

## Future Enhancements

- Add blog functionality
- Implement project filtering/search
- Add testimonials/reviews section
- Email notifications for contact forms
- Analytics integration
- Newsletter subscription
- SEO optimization
- Dark mode toggle

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please create an issue or contact me through the portfolio website's contact form.

---

**Happy coding! 🚀**
# portfolio
