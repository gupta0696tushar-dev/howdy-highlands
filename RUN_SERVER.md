# How to Run the Local Server

## ⚠️ Current Issue

**Django 1.11.29 is NOT compatible with Python 3.14.0**

The error you're seeing:
```
ModuleNotFoundError: No module named 'django.utils.six.moves'
```

This is because Django 1.11 was designed for Python 3.4-3.7, and Python 3.14 removed some compatibility features.

## ✅ Solution: Install Python 3.7

### Step 1: Download Python 3.7

1. Go to: https://www.python.org/downloads/release/python-3710/
2. Download: **Windows x86-64 executable installer**
3. Run the installer
4. **Important**: Check "Add Python 3.7 to PATH" during installation

### Step 2: Recreate Virtual Environment with Python 3.7

```powershell
# Navigate to project directory
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master

# Remove old venv (if exists)
Remove-Item -Recurse -Force venv -ErrorAction SilentlyContinue

# Create new venv with Python 3.7
py -3.7 -m venv venv

# Activate virtual environment
venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements-minimal.txt
```

### Step 3: Create .env File

Create a file named `.env` in the root directory with:
```
SECRET_KEY=django-insecure-change-this-key-12345
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### Step 4: Run Migrations

```powershell
cd src
python manage.py migrate
```

### Step 5: Start the Server

```powershell
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 6: Open in Browser

Visit: **http://127.0.0.1:8000/**

---

## 🚀 Quick Start (After Python 3.7 is Installed)

```powershell
# One-time setup
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master
py -3.7 -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements-minimal.txt

# Create .env file (copy from .env.example or create manually)

# Run migrations
cd src
python manage.py migrate

# Start server
python manage.py runserver
```

---

## 📝 Alternative: Use Docker (If Available)

If you have Docker installed, you could create a Dockerfile with Python 3.7, but installing Python 3.7 directly is simpler.

---

## ❓ Why This Happens

- Django 1.11 was released in 2017 and supports Python 3.4-3.7
- Python 3.14 was released in 2024 and removed some compatibility features
- The `django.utils.six` module that Django 1.11 relies on doesn't work with Python 3.14

## 💡 Future Consideration

For long-term maintenance, consider upgrading to Django 2.2 LTS or Django 3.2+ which support newer Python versions, but this would require code changes.

