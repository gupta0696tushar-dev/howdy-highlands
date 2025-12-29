# Howdy Highlands

A Django-based travel and adventure booking platform.

## Project Overview

This is a Django 1.11 project for managing travel destinations, adventure packages, and bookings. The project includes features for:
- Destination packages and itineraries
- Adventure activities
- Upcoming trips
- User profiles and bookings
- Gallery and travel diaries
- Payment integration

## Requirements

- Python 3.6+ (Python 3.7 recommended for compatibility)
- pip
- virtualenv (optional but recommended)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/gupta0696tushar-dev/howdy-highlands.git
   cd howdy-highlands
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example env file
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations**
   ```bash
   cd src
   python manage.py migrate
   ```

6. **Create a superuser** (optional)
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
howdy-highlands/
├── src/                    # Main project directory
│   ├── howdyhighlands/    # Django project settings
│   ├── homepage/          # Main application
│   ├── manage.py          # Django management script
│   └── db.sqlite3         # Database (created after migrations)
├── static/                # Static files (CSS, JS, images)
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

- `SECRET_KEY`: Django secret key (required)
- `DEBUG`: Set to `True` for development (default: `True`)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `EMAIL_HOST`: SMTP server (optional)
- `EMAIL_HOST_USER`: Email username (optional)
- `EMAIL_HOST_PASSWORD`: Email password (optional)
- `EMAIL_PORT`: SMTP port (default: 587)
- `EMAIL_USE_TLS`: Use TLS for email (default: True)

### Database

The project uses SQLite3 by default. The database file (`db.sqlite3`) will be created automatically when you run migrations.

## Features

- **Destination Management**: Browse and search destinations
- **Adventure Packages**: View and book adventure activities
- **Upcoming Trips**: See and book upcoming trips
- **User Profiles**: Manage user accounts and bookings
- **Gallery**: Browse travel photos
- **Travel Diaries**: Read travel articles and posts
- **Payment Integration**: Process bookings and payments

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` after creating a superuser.

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. **Database errors**: Run migrations:
   ```bash
   cd src
   python manage.py migrate
   ```

3. **Static files not loading**: Collect static files:
   ```bash
   cd src
   python manage.py collectstatic
   ```

4. **Port already in use**: Use a different port:
   ```bash
   python manage.py runserver 8001
   ```

## Notes

- This project was originally built with Django 1.11.4
- Some dependencies may have compatibility issues with Python 3.9+
- For production deployment, ensure `DEBUG=False` and set proper `ALLOWED_HOSTS`
- Never commit `.env` file with real credentials

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]

