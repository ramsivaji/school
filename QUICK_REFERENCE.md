# 🚀 Quick Reference & Troubleshooting

## ⚡ Quick Commands

### Initial Setup (One Time)
```powershell
cd d:\djangoo\school\school
python manage.py makemigrations
python manage.py migrate
python manage.py create_subjects
```

### Run Server
```powershell
cd d:\djangoo\school\school
python manage.py runserver
```

### Access Points
- **Home**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/
- **Student Login**: http://127.0.0.1:8000/student/login/
- **Teacher Login**: http://127.0.0.1:8000/teacher/login/

---

## 🧪 Testing Steps

### Test as Student
```
1. Go to http://127.0.0.1:8000/
2. Click "Student Register"
3. Enter:
   - Roll Number: S001
   - Full Name: Test Student
   - Class: 10-A
   - Phone: 9999999999
   - Password: test123
   - Confirm: test123
4. Click "Register"
5. Click "Sign In" (auto-redirects to login)
6. Login with:
   - Roll: S001
   - Password: test123
7. See empty dashboard
8. Ask teacher to enter marks (next step)
```

### Test as Teacher
```
1. Go to http://127.0.0.1:8000/
2. Click "Teacher Register"
3. Enter:
   - Full Name: Test Teacher
   - Email: teacher@test.com
   - Employee ID: T001
   - Subject: Mathematics (select from dropdown)
   - Phone: 9999999999
   - Password: test123
   - Confirm: test123
4. Click "Register"
5. Click "Sign In" (auto-redirects to login)
6. Login with:
   - Email: teacher@test.com
   - Password: test123
7. See dashboard with student list
8. Click "ENTER" for Test Student
9. Enter marks: 85
10. Click "SAVE MARKS"
11. Return to dashboard
12. See marks updated to "85"
13. Switch back to student account
14. See marks now appear on student dashboard
```

---

## 🐛 Troubleshooting

### Issue: "No such table" error
**Solution:**
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Subjects not showing
**Solution:**
```bash
python manage.py create_subjects
```

### Issue: Login fails
**For Students:** Check roll number is exact (case-sensitive)
**For Teachers:** Use email, not username

**Solution:** Check in Django admin if user exists
```bash
python manage.py shell
from app.models import student, teacher
student.objects.all()  # Check students
teacher.objects.all()  # Check teachers
```

### Issue: Marks not appearing on student dashboard
**Solution:**
1. Verify teacher subject matches mark subject
2. Check mark exists: http://127.0.0.1:8000/admin/app/marks/
3. Refresh page

### Issue: "Subject cannot be None"
**Solution:** Teacher needs to select a subject during registration

### Issue: Port 8000 already in use
**Solution:** Use different port
```bash
python manage.py runserver 8001
# Then access at http://127.0.0.1:8001/
```

### Issue: CSS/Icons not loading
**Solution:** This is normal in development. CSS loads from CDN. Check internet connection.

---

## 📝 Database Reset

To completely reset and start fresh:

```bash
# Delete database
del db.sqlite3

# Delete migrations (keep __init__.py)
cd app/migrations
del *.py  # except __init__.py

# Recreate everything
cd ../..
python manage.py makemigrations
python manage.py migrate
python manage.py create_subjects

# Create admin (optional)
python manage.py createsuperuser
```

---

## 🔧 Configuration Files

### Key Settings in `settings.py`
```python
# Already configured for this project
DEBUG = True
ALLOWED_HOSTS = []
INSTALLED_APPS = [..., 'app']
TEMPLATES_DIR = BASE_DIR / 'templates'
```

### URL Patterns in `urls.py`
```python
path('', include('app.urls')),  # All app URLs
path('admin/', admin.site.urls)  # Admin
```

---

## 📊 Admin Panel Guide

### Access Admin
1. Go to http://127.0.0.1:8000/admin/
2. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```
3. Login

### What You Can Do
- ✅ Add/Edit/Delete Subjects
- ✅ Add/Edit/Delete Students
- ✅ Add/Edit/Delete Teachers
- ✅ Add/Edit/Delete Marks
- ✅ Manage Users
- ✅ View Permissions

### Quick Admin Tasks
```
1. Add new subject:
   - Go to Subjects
   - Click "Add Subject"
   - Enter name and code
   - Save

2. Add marks manually:
   - Go to Marks
   - Click "Add Mark"
   - Select Student, Subject, Marks
   - Grade auto-calculates
   - Save

3. View all students:
   - Go to Students
   - See list with roll numbers
```

---

## 💾 Backup Database

### Backup
```bash
# Copy database file
copy db.sqlite3 db.sqlite3.backup
```

### Restore
```bash
# Replace database
copy db.sqlite3.backup db.sqlite3
```

---

## 🔄 Common Workflows

### Add a New Subject
```
Admin Panel:
1. Admin > Subjects > Add Subject
2. Name: "Physical Education"
3. Code: "PE"
4. Save
```

### Add a Teacher
```
Web Interface:
1. Go to /teacher/register/
2. Fill all fields
3. Select subject from dropdown
4. Register
5. Login
6. Start entering marks
```

### Add a Student
```
Web Interface:
1. Go to /student/register/
2. Fill all fields
3. Register
4. Wait for teacher to enter marks
5. Login to see marks
```

---

## 📈 Statistics

After testing, check:
- Total subjects created: `python manage.py shell` → `from app.models import subject; subject.objects.count()`
- Total students: `from app.models import student; student.objects.count()`
- Total teachers: `from app.models import teacher; teacher.objects.count()`
- Total marks: `from app.models import Marks; Marks.objects.count()`

---

## 🚀 Deployment Ready

This app is ready for production deployment to:
- ✅ Heroku
- ✅ PythonAnywhere
- ✅ AWS
- ✅ Google Cloud
- ✅ Azure
- ✅ DigitalOcean

For deployment, follow official Django deployment guide.

---

## 📞 Getting Help

1. **Django Docs**: https://docs.djangoproject.com/
2. **Bootstrap Docs**: https://getbootstrap.com/
3. **Bootstrap Icons**: https://icons.getbootstrap.com/
4. **Stack Overflow**: Tag with `django`

---

## ✅ Checklist Before Using

- [ ] Python 3.8+ installed
- [ ] Django installed (`pip install django`)
- [ ] Migrations created (`makemigrations`)
- [ ] Migrations applied (`migrate`)
- [ ] Subjects created (`create_subjects`)
- [ ] Server runs (`runserver`)
- [ ] Can access http://127.0.0.1:8000/

---

## 🎯 Next Steps

1. **Test thoroughly** with multiple students and teachers
2. **Customize** subject names/codes as needed
3. **Add more subjects** if needed
4. **Create sample data** in admin panel
5. **Deploy** when ready
6. **Train users** (teachers and students)
7. **Monitor** usage and performance

---

**Everything is set up and ready to go! 🎉**
