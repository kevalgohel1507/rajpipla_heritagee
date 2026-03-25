# Rajpipla Palace Heritage Website

A comprehensive Django-based web application showcasing the heritage, history, and tourism information about the historic Rajpipla Palace. This platform provides virtual tours, event management, booking systems, and immersive 3D experiences for visitors and heritage enthusiasts.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Database](#database)
- [Contributing](#contributing)
- [License](#license)

## 🏰 Overview

The Rajpipla Palace Heritage Website is an interactive digital platform dedicated to preserving and sharing the rich heritage of Rajpipla Palace. It combines traditional web technologies with modern features like virtual tours, 3D modeling, and online booking systems to create an engaging user experience.

## ✨ Features

- **Heritage Information Management**
  - Detailed palace information and architectural documentation
  - Historical timeline and events tracking
  - Rich text editing with CKEditor for content management

- **Virtual Tours**
  - Interactive 360° virtual palace tours
  - 3D model integration for detailed exploration
  - Multiple tour routes and guide systems

- **Gallery**
  - High-quality image gallery of palace architecture
  - Event photo galleries
  - Tourism-related imagery

- **Event Management**
  - Historical events timeline
  - Event details with images and descriptions
  - Event booking and registration

- **Booking System**
  - Online booking and reservations
  - Tourism package booking
  - Visitor management

- **Admin Dashboard**
  - Django admin interface for content management
  - Easy upload and management of images and 3D models
  - User and booking management

- **Responsive Design**
  - Bootstrap 5 integration
  - Mobile-friendly interface
  - Optimized for all device sizes

## 🛠 Tech Stack

### Backend
- **Django 4.2.7** - Web framework
- **Python** - Programming language
- **Django REST Framework** - RESTful API development
- **CKEditor** - Rich text editor for content management
- **SQLite/PostgreSQL** - Database

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling
- **JavaScript** - Interactivity
- **Bootstrap 5** - CSS Framework
- **Crispy Forms** - Form rendering with Bootstrap

### Additional Libraries
- **django-crispy-forms** - Bootstrap-integrated form templates
- **python-decouple** - Environment variable management
- **Pillow** - Image processing

## 📁 Project Structure

```
rajpiplas/
├── RajpiplaPalace/          # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── heritage/                # Main Django app
│   ├── models.py            # Database models (PalaceInfo, HistoricalEvent, Booking, etc.)
│   ├── views.py             # View logic
│   ├── urls.py              # App URL routing
│   ├── forms.py             # Form definitions
│   ├── admin.py             # Admin customization
│   ├── management/          # Custom management commands
│   │   └── commands/
│   │       └── load_initial_data.py
│   ├── migrations/          # Database migrations
│   └── templatetags/        # Custom Django template tags
│
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── home.html            # Homepage
│   ├── history.html         # Palace history
│   ├── events.html          # Events listing
│   ├── event_detail.html    # Event details
│   ├── gallery.html         # Image gallery
│   ├── virtual_tour.html    # Virtual tour interface
│   ├── tour_guide.html      # Tour guide information
│   ├── contact.html         # Contact page
│   ├── search_results.html  # Search results
│   └── include/             # Reusable template components
│       ├── _navbar.html
│       ├── _footer.html
│       ├── _carousel.html
│       └── images/
│
├── static/                  # Static files (Development)
│   ├── css/
│   │   ├── custom.css
│   │   └── style.css
│   ├── js/
│   │   ├── main.js
│   │   └── virtual_tour.js
│   └── images/
│
├── media/                   # User-uploaded files
│   ├── images/
│   │   ├── palace/
│   │   ├── gallery/
│   │   ├── events/
│   │   ├── tourism/
│   │   └── virtual_tours/
│   └── 3d_models/
│
├── db.sqlite3               # SQLite database
├── manage.py                # Django management script
└── README.md                # This file
```

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd rajpiplas
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Key packages that will be installed:
   - Django==4.2.7
   - djangorestframework
   - django-crispy-forms
   - crispy-bootstrap5
   - django-ckeditor
   - Pillow
   - python-decouple

4. **Create a `.env` file** in the project root
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

## ⚙️ Configuration

### Django Settings

Key configurations in `RajpiplaPalace/settings.py`:

- **Database**: SQLite by default (configurable to PostgreSQL)
- **Static Files**: Located in `static/` directory
- **Media Files**: User uploads stored in `media/` directory
- **Installed Apps**: Includes REST Framework, CKEditor, Crispy Forms, and Heritage app
- **Templates**: Located in `templates/` directory

### Environment Variables

Configure the following in your `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Required |
| `DEBUG` | Debug mode | True |
| `ALLOWED_HOSTS` | Allowed domains | localhost,127.0.0.1 |
| `DATABASE_URL` | Database connection string | SQLite |

## 🚀 Running the Application

### 1. Apply Database Migrations
```bash
python manage.py migrate
```

### 2. Load Initial Data (Optional)
```bash
python manage.py load_initial_data
```

### 3. Create a Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

### 4. Collect Static Files
```bash
python manage.py collectstatic
```

### 5. Run the Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://localhost:8000`

### Access Admin Panel
Navigate to `http://localhost:8000/admin` and login with your superuser credentials.

## 🗄️ Database

### Models

- **PalaceInfo**: Main palace information, architecture, and status
- **HistoricalEvent**: Important historical events with dates and images
- **Booking**: Visitor bookings and reservations
- **Gallery**: Image collections and albums
- **TourGuide**: Guide information and tour scheduling

### Migrations

Database migrations are located in `heritage/migrations/`. To run migrations:

```bash
python manage.py migrate                    # Apply all migrations
python manage.py makemigrations heritage    # Create new migrations
python manage.py showmigrations             # View migration status
```

## 🌐 Key Views & URLs

- `/` - Homepage
- `/history/` - Palace history and information
- `/events/` - Events listing
- `/gallery/` - Image gallery
- `/virtual-tour/` - Virtual tour interface
- `/tour-guide/` - Tour guide information
- `/contact/` - Contact form
- `/search/` - Search functionality
- `/admin/` - Admin panel

## 👥 Contributing

1. Create a new branch for your feature
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit
   ```bash
   git commit -m "Add your commit message"
   ```

3. Push to the repository
   ```bash
   git push origin feature/your-feature-name
   ```

4. Create a Pull Request

## 📝 License

This project is part of the Code Catalyst Hackathon. All rights reserved.

## 📞 Support

For issues, questions, or suggestions, please reach out to the development team or create an issue in the repository.

---

**Last Updated**: March 2026
**Version**: 1.0.0
