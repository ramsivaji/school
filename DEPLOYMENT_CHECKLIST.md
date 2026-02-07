# 🚀 DEPLOYMENT CHECKLIST - FREE HOSTING

## Quick Reference for Deploying to PythonAnywhere

---

## ✅ PRE-DEPLOYMENT (Do These First)

### Local Machine Setup

- [ ] `pip freeze > requirements.txt` - Create dependencies list
- [ ] Generate new SECRET_KEY:
  ```bash
  python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
  ```
- [ ] Copy SECRET_KEY value
- [ ] Create `.gitignore` file (see PRODUCTION_SETTINGS.md)
- [ ] Update `settings.py`:
  - [ ] `DEBUG = False`
  - [ ] `ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']`
  - [ ] `SECRET_KEY = 'paste-new-key-here'`
  - [ ] `STATIC_ROOT = os.path.join(BASE_DIR, 'static')`
- [ ] Test locally:
  ```bash
  python manage.py check --deploy
  ```
- [ ] Commit to GitHub:
  ```bash
  git add .
  git commit -m "Prepare for deployment"
  git push origin main
  ```

---

## 🌐 PYTHONANYWHERE SETUP (15 minutes)

### Step 1: Create Account
- [ ] Go to https://www.pythonanywhere.com/
- [ ] Click "Sign up"
- [ ] Choose "Beginner" (free plan)
- [ ] Complete signup with email

### Step 2: Access Your Account
- [ ] Check email and verify
- [ ] Login to PythonAnywhere
- [ ] You should see dashboard

### Step 3: Upload Your Project
- [ ] Open "Bash" console
- [ ] Run:
  ```bash
  cd /home/yourusername
  git clone https://github.com/yourusername/school-management.git
  cd school-management
  ```
- [ ] Wait for download to complete

### Step 4: Create Web App
- [ ] Click "Web" in left menu
- [ ] Click "Add a new web app"
- [ ] Choose "Manual configuration"
- [ ] Select "Python 3.10"
- [ ] Click "Create"

### Step 5: Configure Web App
- [ ] Go to "Web" tab
- [ ] Under "Code" section:
  - [ ] WSGI configuration file: Update path to your project
  - [ ] Add project path: `/home/yourusername/school-management`
- [ ] Under "Virtualenv":
  - [ ] Click on virtualenv area
  - [ ] Create one if needed, or use existing
  - [ ] Install packages:
    ```bash
    pip install django mysqlclient
    ```

### Step 6: Setup MySQL Database
- [ ] Click "Databases" in left menu
- [ ] Click "Create a new MySQL database"
- [ ] Database name: `yourusername$school`
- [ ] Choose strong password (NOT '1234')
- [ ] Note: Host will be `yourusername.mysql.pythonanywhere-services.com`
- [ ] Copy these credentials

### Step 7: Update settings.py for Database
- [ ] In Bash console, edit settings:
  ```bash
  nano school/settings.py
  ```
- [ ] Find DATABASES section
- [ ] Replace with:
  ```python
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.mysql',
          'NAME': 'yourusername$school',
          'USER': 'yourusername',
          'PASSWORD': 'your-db-password-here',
          'HOST': 'yourusername.mysql.pythonanywhere-services.com',
          'PORT': '3306',
      }
  }
  ```
- [ ] Save (Ctrl+X, Y, Enter)

### Step 8: Run Django Setup
- [ ] In Bash, run:
  ```bash
  cd /home/yourusername/school-management
  python manage.py migrate
  python manage.py createsuperuser
  python manage.py collectstatic --noinput
  ```
- [ ] Wait for completion

### Step 9: Reload Web App
- [ ] Go to "Web" tab
- [ ] Click "Reload" (green button at top)
- [ ] Status should be green

### Step 10: Test Your Site
- [ ] Visit: `https://yourusername.pythonanywhere.com`
- [ ] Should see your homepage
- [ ] Try to login: `https://yourusername.pythonanywhere.com/admin`
- [ ] Use credentials from createsuperuser

---

## ✨ TESTING CHECKLIST (After Deployment)

- [ ] Homepage loads without errors
- [ ] Student login page works
- [ ] Teacher login page works
- [ ] Student registration works
- [ ] Teacher registration works
- [ ] Can create student account
- [ ] Can create teacher account
- [ ] Admin panel accessible at /admin/
- [ ] Admin can view students, teachers, marks
- [ ] Teacher can enter marks
- [ ] Student can view marks
- [ ] All CSS styles load (not broken)
- [ ] All images load properly
- [ ] Forms submit correctly
- [ ] No "Static files not found" errors

---

## 🔐 SECURITY VERIFICATION

- [ ] DEBUG is False (check by trying invalid URL - should show generic error)
- [ ] SECRET_KEY is changed from default
- [ ] Password not '1234' (use strong password)
- [ ] HTTPS working (green lock icon)
- [ ] CSRF tokens on all forms
- [ ] Login required on protected pages
- [ ] Can't access other student's marks
- [ ] Teacher can only access their subject

---

## 🐛 TROUBLESHOOTING

### Issue: "Page not found"
- [ ] Check that web app is reloaded
- [ ] Check URL is correct (https:// not http://)
- [ ] Check status light is green

### Issue: Database error
- [ ] Check database credentials in settings.py
- [ ] Verify database was created
- [ ] Run `python manage.py migrate` again

### Issue: Static files not loading (CSS/Images broken)
- [ ] Run in Bash: `python manage.py collectstatic --noinput`
- [ ] Click "Reload" in Web tab
- [ ] Clear browser cache (Ctrl+Shift+Delete)

### Issue: "500 Internal Server Error"
- [ ] Check PythonAnywhere "Server log"
- [ ] Check "Error log" at bottom of Web tab
- [ ] Look for specific error message
- [ ] Fix error locally and re-push to GitHub

### Issue: Can't login
- [ ] Verify createsuperuser was run
- [ ] Check database has users table
- [ ] Try admin panel: /admin/

---

## 📱 SHARED WITH USERS

Once deployed, share this link:
```
https://yourusername.pythonanywhere.com/
```

Users can:
1. Register as Student or Teacher
2. Login with their credentials
3. Enter/view marks
4. View dashboard

---

## 🎯 SUCCESS CRITERIA

✅ Project is live at `yourusername.pythonanywhere.com`
✅ Can register student account
✅ Can register teacher account
✅ Can login with both accounts
✅ Teachers can enter marks
✅ Students can view marks
✅ Admin panel works
✅ No console errors
✅ HTTPS enabled (green lock)

---

## 📋 AFTER DEPLOYMENT

### Keep these updated:
- [ ] requirements.txt when adding packages
- [ ] settings.py for configuration changes
- [ ] Git commits for code changes
- [ ] Push to GitHub, PythonAnywhere auto-updates

### Daily checks:
- [ ] Monitor error logs
- [ ] Check disk space
- [ ] Verify database connectivity
- [ ] Test critical functions

### Monthly maintenance:
- [ ] Update dependencies: `pip install --upgrade -r requirements.txt`
- [ ] Backup database
- [ ] Check security logs
- [ ] Update Django if needed

---

## 🆘 NEED HELP?

1. **PythonAnywhere Help**: https://help.pythonanywhere.com/
2. **Django Docs**: https://docs.djangoproject.com/
3. **Stack Overflow**: Tag your question with `django` and `pythonanywhere`
4. **YouTube**: Search "Django PythonAnywhere deployment"

---

## ✅ QUICK SUMMARY

**Total Time**: 30-45 minutes
**Free Forever**: Yes
**Maintenance**: Minimal
**Uptime**: 99%+
**Support**: Good community support

**YOU'RE DONE! 🎉 Your school management system is now online!**
