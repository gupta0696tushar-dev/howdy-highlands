# Step-by-Step Guide: Running Locally & Pushing to GitHub

## Part 1: Running on Local Server

### Step 1: Navigate to Project Directory
```bash
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
venv\Scripts\Activate.ps1
# If you get execution policy error, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Then try activating again

# On Windows Command Prompt:
venv\Scripts\activate.bat

# On Linux/Mac:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** If you encounter errors with some packages (especially on Python 3.8+), you may need to use Python 3.7. Some packages like `enum34` and `ipaddress` are only needed for Python < 3.4.

### Step 4: Create Environment Variables File
```bash
# Create .env file in the root directory
# Copy the content from .env.example or create manually
```

Create a file named `.env` in the root directory (`C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master\.env`) with:
```
SECRET_KEY=django-insecure-your-secret-key-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### Step 5: Navigate to src Directory and Run Migrations
```bash
cd src
python manage.py migrate
```

### Step 6: Create Superuser (Optional - for admin access)
```bash
python manage.py createsuperuser
# Follow prompts to create admin user
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The server will start at: **http://127.0.0.1:8000/**

### Step 8: Access the Application
- **Main site:** http://127.0.0.1:8000/
- **Admin panel:** http://127.0.0.1:8000/admin/

---

## Part 2: Pushing to GitHub Repository

### Step 1: Check Git Status
```bash
# Make sure you're in the project root
cd C:\Users\Admin\Desktop\test\howdyclone\howdyfinal-master

# Check if git is initialized
git status
```

If git is not initialized, run:
```bash
git init
```

### Step 2: Add Remote Repository
```bash
# Add the remote repository
git remote add origin https://github.com/gupta0696tushar-dev/howdy-highlands.git

# Verify remote was added
git remote -v
```

If the remote already exists with a different URL, update it:
```bash
git remote set-url origin https://github.com/gupta0696tushar-dev/howdy-highlands.git
```

### Step 3: Check Current Branch
```bash
git branch
```

### Step 4: Create a New Branch (Recommended)
```bash
# Create and switch to a new branch
git checkout -b update-project-setup

# Or if you want to use main/master:
git checkout -b main
# or
git checkout -b master
```

### Step 5: Stage Your Changes
```bash
# See what files have changed
git status

# Add all changes
git add .

# Or add specific files:
git add requirements.txt
git add README.md
git add SETUP.md
git add CHANGES.md
git add .env.example
git add .gitignore
git add src/howdyhighlands/settings.py
git add src/homepage/models.py
```

**Important:** Make sure `.env` file is NOT added (it should be in .gitignore)

### Step 6: Commit Your Changes
```bash
git commit -m "Update project: Add requirements.txt, fix settings.py, add documentation

- Add comprehensive requirements.txt with all dependencies
- Remove hardcoded credentials from settings.py
- Add environment variable support with python-dotenv
- Fix Python 3 compatibility (__unicode__ to __str__)
- Add README.md, SETUP.md, and CHANGES.md documentation
- Add .env.example template
- Update .gitignore"
```

### Step 7: Push to GitHub
```bash
# Push to the remote repository
# If this is the first push:
git push -u origin main
# or
git push -u origin master
# or if you created a branch:
git push -u origin update-project-setup
```

If you get authentication errors, you may need to:
- Use a Personal Access Token instead of password
- Set up SSH keys
- Use GitHub CLI

### Step 8: Create Pull Request

1. Go to: https://github.com/gupta0696tushar-dev/howdy-highlands
2. You should see a banner saying "Your recently pushed branches" with a "Compare & pull request" button
3. Click "Compare & pull request"
4. Fill in the PR title and description:
   - **Title:** "Update project setup and make it runnable locally"
   - **Description:** 
     ```
     This PR updates the project to be runnable on modern systems:
     
     - Added requirements.txt with all necessary dependencies
     - Removed hardcoded credentials from settings.py
     - Added environment variable support
     - Fixed Python 3 compatibility issues
     - Added comprehensive documentation (README, SETUP guide)
     - Updated .gitignore
     
     The project can now be set up locally with minimal steps.
     ```
5. Click "Create pull request"

---

## Troubleshooting

### If pip install fails:
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Try installing again
pip install -r requirements.txt
```

### If Python version issues:
- Use Python 3.7 for best compatibility
- Some packages may not work with Python 3.9+

### If git push fails:
```bash
# If remote repository has content, pull first:
git pull origin main --allow-unrelated-histories

# Then push:
git push -u origin main
```

### If authentication fails:
- Generate a Personal Access Token: https://github.com/settings/tokens
- Use token as password when prompted
- Or set up SSH: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### If migrations fail:
```bash
# Try making migrations first:
python manage.py makemigrations

# Then migrate:
python manage.py migrate
```

---

## Quick Reference Commands

### Running Locally:
```bash
cd src
python manage.py runserver
```

### Git Commands:
```bash
git status                    # Check status
git add .                     # Stage all changes
git commit -m "message"       # Commit changes
git push origin branch-name   # Push to GitHub
```

### Common Django Commands:
```bash
python manage.py migrate              # Run migrations
python manage.py createsuperuser     # Create admin user
python manage.py collectstatic       # Collect static files
python manage.py runserver           # Start dev server
python manage.py runserver 8001      # Start on different port
```

