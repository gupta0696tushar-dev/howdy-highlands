# Virtual Environment Setup Guide

## Step-by-Step: Setting Up Virtual Environment and Installing Dependencies

### Step 1: Open Terminal/PowerShell
Navigate to your project directory:
```bash
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

This creates a folder named `venv` in your project directory.

### Step 3: Activate Virtual Environment

**For Windows PowerShell:**
```powershell
venv\Scripts\Activate.ps1
```

**If you get an execution policy error**, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then try activating again:
```powershell
venv\Scripts\Activate.ps1
```

**For Windows Command Prompt (CMD):**
```cmd
venv\Scripts\activate.bat
```

**For Git Bash:**
```bash
source venv/Scripts/activate
```

**You'll know it's activated when you see `(venv)` at the beginning of your command prompt:**
```
(venv) C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master>
```

### Step 4: Upgrade pip (Recommended)
```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install all the packages listed in `requirements.txt`. It may take a few minutes.

### Step 6: Verify Installation
```bash
pip list
```

You should see Django and other packages listed.

### Step 7: Create .env File
Create a `.env` file in the root directory with:
```
SECRET_KEY=django-insecure-change-this-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### Step 8: Run Migrations
```bash
cd src
python manage.py migrate
```

### Step 9: Start Development Server
```bash
python manage.py runserver
```

### Step 10: Access the Application
Open your browser and go to: **http://127.0.0.1:8000/**

---

## Important Notes

### Deactivating Virtual Environment
When you're done working, you can deactivate the virtual environment:
```bash
deactivate
```

### Reactivating Later
Next time you want to work on the project:
1. Navigate to project directory
2. Activate: `venv\Scripts\Activate.ps1` (PowerShell) or `venv\Scripts\activate.bat` (CMD)
3. Your virtual environment is ready!

### Virtual Environment Location
- The `venv` folder contains your isolated Python environment
- **Never commit `venv/` to git** (it's already in .gitignore)
- Each developer should create their own virtual environment

### Troubleshooting

**If pip install fails:**
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Try installing again
pip install -r requirements.txt
```

**If you get "python: command not found":**
- Try `python3` instead of `python`
- Or use full path: `C:\Python3x\python.exe -m venv venv`

**If packages fail to install:**
- Make sure you're using Python 3.6 or 3.7 (check with `python --version`)
- Some packages may not work with Python 3.9+

**If activation script doesn't work:**
- Make sure you're in the project root directory
- Check that `venv` folder exists
- Try the full path: `.\venv\Scripts\Activate.ps1`

---

## Complete Command Sequence (Copy-Paste Ready)

```powershell
# Navigate to project
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master

# Create virtual environment
python -m venv venv

# Activate (PowerShell)
venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Create .env file (manually create this file)
# Then run migrations
cd src
python manage.py migrate

# Start server
python manage.py runserver
```

