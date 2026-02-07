# Production Settings Configuration for Django

## For PythonAnywhere Deployment

### Step 1: Update settings.py for Production

Replace the following in your `school/settings.py`:

```python
# ==================== SECURITY ====================

DEBUG = False  # Change from True to False

ALLOWED_HOSTS = [
    'yourusername.pythonanywhere.com',  # Replace with your domain
    'localhost',
    '127.0.0.1'
]

# Generate a new SECRET_KEY
# Run this in Python: from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())
SECRET_KEY = 'django-insecure-NEW-KEY-HERE'  # Replace with new secure key

# ==================== STATIC FILES ====================

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

# ==================== CSRF ====================

CSRF_TRUSTED_ORIGINS = [
    'https://yourusername.pythonanywhere.com',
]

# ==================== SESSION ====================

SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Strict'
CSRF_COOKIE_SECURE = True

# ==================== LOGGING ====================

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/tmp/django_errors.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

---

## Step 2: Create a .gitignore File

Create file: `d:\djangoo\school\school\.gitignore`

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Django
*.log
local_settings.py
db.sqlite3
/media
/static
.env

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Database
*.sqlite3
*.db

# Environment variables
.env
.env.local
```

---

## Step 3: Create .env File (For Local Development)

Create file: `d:\djangoo\school\school\.env`

```
DEBUG=True
SECRET_KEY=your-local-secret-key-here
DB_NAME=school
DB_USER=root
DB_PASSWORD=1234
DB_HOST=localhost
DB_PORT=3306
ALLOWED_HOSTS=localhost,127.0.0.1
```

**Note**: Never commit .env to GitHub!

---

## Step 4: Create env.example File (For Reference)

Create file: `d:\djangoo\school\school\env.example`

```
# Copy this file to .env and fill in your values
# This file is safe to commit to GitHub (no secrets here)

DEBUG=False
SECRET_KEY=your-secure-key-here
DB_NAME=school
DB_USER=root
DB_PASSWORD=your-secure-password
DB_HOST=your-mysql-host
DB_PORT=3306
ALLOWED_HOSTS=yourdomain.pythonanywhere.com,www.yourdomain.com
```

---

## Step 5: Update requirements.txt

Your current requirements.txt includes many packages you don't need for production.

Create a clean `requirements-prod.txt`:

```
Django==6.0.1
mysqlclient==2.2.7
gunicorn==23.0.0
whitenoise==6.6.0
dj-database-url==2.1.0
python-decouple==3.8
```

For production deployment, use:
```bash
pip install -r requirements-prod.txt
```

---

## Step 6: Commands to Run Before Deploying

```bash
# 1. Generate new SECRET_KEY
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# 2. Collect static files
python manage.py collectstatic --noinput

# 3. Check for issues
python manage.py check --deploy

# 4. Run migrations
python manage.py migrate

# 5. Create superuser
python manage.py createsuperuser
```

---

## Step 7: WSGI Configuration for PythonAnywhere

In PythonAnywhere web console, edit WSGI file at:
`/var/www/yourusername_pythonanywhere_com_wsgi.py`

Replace content with:

```python
import os
import sys

# Add your project directory to the sys.path
project_home = u'/home/yourusername/school-management'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Change to your project directory
os.chdir(project_home)

# Set up Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'school.settings'

# Import Django and set it up
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

---

## Step 8: PythonAnywhere Bash Commands

```bash
# Navigate to your project
cd /home/yourusername/school-management

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Test the app
python manage.py test
```

---

## Step 9: MySQL Database Setup on PythonAnywhere

In PythonAnywhere:
1. Go to **Databases** tab
2. Click **Create a new MySQL database**
3. Database name: `yourusername$school`
4. Password: Choose strong password (not '1234')

Update settings.py:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'yourusername$school',
        'USER': 'yourusername',
        'PASSWORD': 'your-db-password',
        'HOST': 'yourusername.mysql.pythonanywhere-services.com',
        'PORT': '3306',
    }
}
```

---

## Step 10: Reload Web App

In PythonAnywhere:
1. Go to **Web** tab
2. Click **Reload** button
3. Check status (green = good)

---

## Testing Deployment

### Check for Django Issues
```bash
python manage.py check --deploy
```

### Expected output (green checkmarks):
```
System check identified some issues:

WARNINGS:
?: (security.W004) You have not set a value for the SECURE_HSTS_SECONDS setting. ...
```

(Warnings are okay, errors are not)

---

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: 
```bash
pip install -r requirements.txt
```

### Issue: "RuntimeError: Database access is not allowed during system checks"
**Solution**: In settings.py, add:
```python
if os.environ.get('RUNNING_MANAGE_PY'):
    DATABASES = {...}
```

### Issue: "CSRF token missing"
**Solution**: Add to all forms in templates:
```html
{% csrf_token %}
```

### Issue: Static files not loading
**Solution**:
```bash
python manage.py collectstatic --clear --noinput
```

---

## Security Checklist Before Going Live

- [ ] DEBUG = False
- [ ] SECRET_KEY changed to new secure value
- [ ] ALLOWED_HOSTS updated with your domain
- [ ] Database password changed from '1234'
- [ ] HTTPS enabled (auto on PythonAnywhere)
- [ ] CSRF protection enabled
- [ ] Session cookies are secure
- [ ] Static files collected
- [ ] Migrations applied
- [ ] Test login/register works
- [ ] Admin panel accessible at /admin/

---

## Final Deployment Steps Summary

1. ✅ Create new SECRET_KEY
2. ✅ Set DEBUG = False
3. ✅ Update ALLOWED_HOSTS
4. ✅ Change database password
5. ✅ Create requirements-prod.txt
6. ✅ Create .gitignore
7. ✅ Push to GitHub
8. ✅ Create PythonAnywhere account
9. ✅ Upload project
10. ✅ Configure MySQL database
11. ✅ Install dependencies
12. ✅ Run migrations
13. ✅ Collect static files
14. ✅ Reload web app
15. ✅ Test at yourdomain.pythonanywhere.com

**Total Time**: 45 minutes to 1 hour

---

## Next: Quick PythonAnywhere Setup

See `FREE_HOSTING_GUIDE.md` for step-by-step instructions on deploying to PythonAnywhere!
