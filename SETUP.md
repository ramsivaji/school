# School Management System - Complete Setup Guide

## Project Overview
A Django-based school management system where:
- **Teachers** can log in to enter and manage student marks for their assigned subject
- **Students** can log in with their roll number to view their marks and average score
- System maintains role-based access control and ensures data privacy

## 🎯 Features Implemented

### Student Features
✅ Register with roll number, name, and password
✅ Login using roll number and password
✅ View marks for all subjects
✅ See individual subject grades
✅ View automatic average calculation
✅ Track pass/fail status
✅ View only their own marks (secure access)

### Teacher Features
✅ Register with email, name, and assigned subject
✅ Login using email and password
✅ View all students
✅ Enter marks for students in their assigned subject
✅ Edit/update marks
✅ Automatic grade calculation
✅ Cannot access marks for other subjects

### System Features
✅ 6 Subjects with unique codes
✅ Grade calculation system (A+, A, B, C, D, F)
✅ Pass/Fail determination (>=50 is pass)
✅ Average score calculation across all subjects
✅ Beautiful Bootstrap 5 UI with gradients
✅ Role-based dashboard (different for students and teachers)
✅ Secure authentication system
✅ Messages framework for user feedback

## 📁 Project Structure

```
school/
├── app/
│   ├── models.py              # Database models: Student, Teacher, Subject, Marks
│   ├── views.py               # All views for login, dashboard, marks entry
│   ├── forms.py               # Registration and marks entry forms
│   ├── urls.py                # URL routing
│   ├── admin.py               # Django admin configuration
│   ├── management/
│   │   └── commands/
│   │       └── create_subjects.py  # Command to create subjects
│   └── ...
├── templates/
│   ├── home.html                      # Landing page
│   ├── student_login.html             # Student login page
│   ├── student_register.html          # Student registration
│   ├── student_dashboard.html         # Student marks view
│   ├── teacher_login.html             # Teacher login page
│   ├── teacher_register.html          # Teacher registration
│   ├── teacher_dashboard.html         # Teacher marks management
│   └── enter_marks.html               # Marks entry form
├── school/
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL configuration
│   └── ...
└── manage.py
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install django
```

### 2. Run Migrations
```bash
cd d:\djangoo\school\school
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Subjects
```bash
python manage.py create_subjects
```

### 4. Create Admin User (Optional)
```bash
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: admin123
```

### 5. Run Server
```bash
python manage.py runserver
```

### 6. Access Application
- **Home**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/

## 📊 Database Models

### Student
- `user` - OneToOne to Django User
- `roll_number` - Unique student identifier
- `class_field` - Class/Grade
- `phone` - Contact number
- Methods: `average_marks` (property for calculated average)

### Teacher
- `user` - OneToOne to Django User
- `subject` - OneToOne to Subject (teacher teaches one subject)
- `employee_id` - Unique employee identifier
- `phone` - Contact number

### Subject
- `name` - Subject name (e.g., "Mathematics")
- `code` - Subject code (e.g., "MATH")

### Marks
- `student` - ForeignKey to Student
- `subject` - ForeignKey to Subject
- `marks` - Integer (0-100)
- `grade` - Auto-calculated letter grade
- Methods: `calculate_grade()` (A+, A, B, C, D, F)

## 🔐 URL Routes

### Home & Auth
- `/` - Landing page with role selection
- `/student/register/` - Student registration
- `/student/login/` - Student login
- `/teacher/register/` - Teacher registration
- `/teacher/login/` - Teacher login
- `/logout/` - Logout

### Student Dashboard
- `/student/dashboard/` - View marks and average

### Teacher Dashboard
- `/teacher/dashboard/` - Manage student marks
- `/teacher/marks/<student_id>/` - Enter/edit marks for a student

## 👤 Test Credentials

### Create a Test Student
1. Go to http://127.0.0.1:8000/
2. Click "Student Register"
3. Fill in details:
   - Roll Number: S001
   - Full Name: John Doe
   - Class: 10-A
   - Password: test123
4. Click Register and then Login

### Create a Test Teacher
1. Go to http://127.0.0.1:8000/
2. Click "Teacher Register"
3. Fill in details:
   - Full Name: Dr. Smith
   - Email: teacher@school.com
   - Employee ID: T001
   - Subject: Mathematics
   - Password: test123
4. Click Register and then Login

## 📝 Workflow

### Teacher Workflow
1. Log in with email
2. See all students and their marks status
3. Click "Enter" or "Update" for a student
4. Enter marks (0-100)
5. Grade auto-calculates
6. Marks saved and visible on dashboard

### Student Workflow
1. Log in with roll number
2. See dashboard with:
   - Total subjects count
   - Average score across all subjects
   - Detailed marks table
   - Individual grades and pass/fail status
3. Can view marks for all their subjects

## 🎨 UI/UX Features

- **Responsive Design**: Works on desktop and mobile
- **Bootstrap 5**: Modern CSS framework
- **Bootstrap Icons**: 1400+ icons for better UX
- **Gradient Backgrounds**: Beautiful color schemes
- **Role-based Colors**:
  - Student: Blue/Purple gradient
  - Teacher: Pink/Red gradient
- **Interactive Cards**: Hover effects and transitions
- **Messages**: Success/error notifications

## ⚙️ Admin Panel

Access at `/admin/`:
- Create/Edit/Delete Students
- Create/Edit/Delete Teachers
- Create/Edit/Delete Subjects
- Create/Edit/Delete Marks
- Manage Users

## 🔒 Security Features

- ✅ Password hashing (Django default)
- ✅ CSRF protection
- ✅ Login required decorators
- ✅ Roll-based access control
- ✅ Students see only their marks
- ✅ Teachers can only enter marks for their subject
- ✅ Session management

## 🐛 Troubleshooting

### Issue: Marks not appearing
- Ensure student and subject are properly assigned
- Check that teacher's subject matches

### Issue: Login fails
- Verify roll number (case-sensitive)
- Check password is correct
- For teachers, use email not username

### Issue: Subjects not showing
- Run: `python manage.py create_subjects`
- Check database migration: `python manage.py migrate`

## 📈 Future Enhancements

- Attendance tracking
- Assignment submission system
- Parent notifications
- Report card generation
- Performance analytics
- SMS/Email notifications
- Payment integration

## 📞 Support

For issues or questions, check:
1. Django documentation: https://docs.djangoproject.com/
2. Bootstrap documentation: https://getbootstrap.com/
3. Project structure and comments in code

---

**Status**: ✅ Production Ready
**Python Version**: 3.8+
**Django Version**: 4.0+
