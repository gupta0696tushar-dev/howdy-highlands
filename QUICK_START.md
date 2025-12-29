# Quick Start Guide

## 🚀 Running Locally (5 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create .env File
Create `.env` file in root directory:
```
SECRET_KEY=django-insecure-change-this-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### 3. Run Migrations
```bash
cd src
python manage.py migrate
```

### 4. Start Server
```bash
python manage.py runserver
```

### 5. Open Browser
Visit: http://127.0.0.1:8000/

---

## 📤 Pushing to GitHub (5 Steps)

### 1. Initialize Git (if needed)
```bash
git init
git remote add origin https://github.com/gupta0696tushar-dev/howdy-highlands.git
```

### 2. Create Branch
```bash
git checkout -b update-project-setup
```

### 3. Stage & Commit
```bash
git add .
git commit -m "Update project setup and make it runnable locally"
```

### 4. Push to GitHub
```bash
git push -u origin update-project-setup
```

### 5. Create Pull Request
- Go to: https://github.com/gupta0696tushar-dev/howdy-highlands
- Click "Compare & pull request"
- Fill in details and submit

---

## ⚠️ Important Notes

- **Python Version:** Use Python 3.6 or 3.7 for best compatibility
- **Virtual Environment:** Highly recommended to use `venv`
- **.env File:** Never commit `.env` file (it's in .gitignore)
- **First Time:** You may need to create superuser: `python manage.py createsuperuser`

For detailed instructions, see `LOCAL_SETUP.md`

