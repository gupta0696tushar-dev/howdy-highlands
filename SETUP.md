# Quick Setup Guide

## Prerequisites
- Python 3.6 or 3.7 (recommended for compatibility with Django 1.11)
- pip

## Steps

1. **Navigate to project directory**
   ```bash
   cd howdy-highlands
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file**
   Create a `.env` file in the root directory with:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
   ```

5. **Run migrations**
   ```bash
   cd src
   python manage.py migrate
   ```

6. **Create superuser** (optional)
   ```bash
   python manage.py createsuperuser
   ```

7. **Run server**
   ```bash
   python manage.py runserver
   ```

Visit http://127.0.0.1:8000/

## Troubleshooting

- If you get import errors, make sure you're in the `src` directory when running manage.py commands
- If static files don't load, run: `python manage.py collectstatic`
- For Python 3.8+, some packages may need updates - consider using Python 3.7

