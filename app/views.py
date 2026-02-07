from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import Http404
from .models import student, teacher, subject, Marks
from .forms import (
    StudentRegistrationForm, TeacherRegistrationForm, MarksEntryForm,
    StudentLoginForm, TeacherLoginForm, MarksUpdateForm
)


def get_user_type(user):
    """Determine if user is a student or teacher"""
    if user.is_authenticated:
        if hasattr(user, 'student'):
            return 'student'
        elif hasattr(user, 'teacher'):
            return 'teacher'
    return None


@require_http_methods(["GET", "POST"])
def home(request):
    """Home page"""
    if request.user.is_authenticated:
        user_type = get_user_type(request.user)
        if user_type == 'student':
            return redirect('student_dashboard')
        elif user_type == 'teacher':
            return redirect('teacher_dashboard')
    
    return render(request, 'home.html')


@require_http_methods(["GET", "POST"])
def student_register(request):
    """Student registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            try:
                # Create user
                user = User.objects.create_user(
                    username=form.cleaned_data['roll_number'],
                    first_name=form.cleaned_data['first_name'],
                    password=form.cleaned_data['password']
                )
                
                # Create student profile
                student_obj = student.objects.create(
                    user=user,
                    roll_number=form.cleaned_data['roll_number'],
                    class_field=form.cleaned_data['class_field'],
                    phone=form.cleaned_data['phone']
                )
                
                messages.success(request, 'Student account created! Please log in.')
                return redirect('student_login')
            except Exception as e:
                messages.error(request, f'Error: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'student_register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def teacher_register(request):
    """Teacher registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST)
        if form.is_valid():
            try:
                # Create user
                user = User.objects.create_user(
                    username=form.cleaned_data['email'],
                    email=form.cleaned_data['email'],
                    first_name=form.cleaned_data['first_name'],
                    password=form.cleaned_data['password']
                )
                
                # Create teacher profile
                teacher_obj = teacher.objects.create(
                    user=user,
                    employee_id=form.cleaned_data['employee_id'],
                    subject=form.cleaned_data['subject'],
                    phone=form.cleaned_data['phone']
                )
                
                messages.success(request, 'Teacher account created! Please log in.')
                return redirect('teacher_login')
            except Exception as e:
                messages.error(request, f'Error: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = TeacherRegistrationForm()
    
    return render(request, 'teacher_register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def student_login(request):
    """Student login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data['identifier']
            password = form.cleaned_data['password']

            student_obj = None
            # Try lookup by roll number first
            try:
                student_obj = student.objects.get(roll_number=identifier)
            except student.DoesNotExist:
                # Try lookup by email (user.email)
                try:
                    user_obj = User.objects.get(email=identifier)
                    student_obj = student.objects.get(user=user_obj)
                except (User.DoesNotExist, student.DoesNotExist):
                    student_obj = None

            if not student_obj:
                messages.error(request, 'Roll number or email not found.')
            else:
                user = authenticate(request, username=student_obj.user.username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f'Welcome {student_obj.user.first_name}!')
                    return redirect('student_dashboard')
                else:
                    messages.error(request, 'Invalid password.')
    else:
        form = StudentLoginForm()
    
    return render(request, 'student_login.html', {'form': form})


@require_http_methods(["GET", "POST"])
def teacher_login(request):
    """Teacher login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = TeacherLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=email, password=password)
            if user is not None and hasattr(user, 'teacher'):
                login(request, user)
                messages.success(request, f'Welcome {user.first_name}!')
                return redirect('teacher_dashboard')
            else:
                messages.error(request, 'Invalid email or password.')
    else:
        form = TeacherLoginForm()
    
    return render(request, 'teacher_login.html', {'form': form})


@login_required(login_url='student_login')
def student_dashboard(request):
    """Student dashboard - view marks and average"""
    try:
        student_obj = student.objects.get(user=request.user)
    except student.DoesNotExist:
        return redirect('home')
    
    marks = Marks.objects.filter(student=student_obj).select_related('subject')
    
    context = {
        'student': student_obj,
        'marks': marks,
        'average': student_obj.average_marks,
        'total_subjects': marks.count()
    }
    
    return render(request, 'student_dashboard.html', context)


@login_required(login_url='teacher_login')
def teacher_dashboard(request):
    """Teacher dashboard - enter marks for students"""
    try:
        teacher_obj = teacher.objects.get(user=request.user)
    except teacher.DoesNotExist:
        return redirect('home')
    
    if not teacher_obj.subject:
        messages.error(request, 'No subject assigned to your account.')
        return redirect('home')
    
    # Get all students and their marks for this subject
    all_students = student.objects.all()
    marks_data = []
    
    for stud in all_students:
        mark = Marks.objects.filter(student=stud, subject=teacher_obj.subject).first()
        marks_data.append({
            'student': stud,
            'mark': mark
        })
    
    context = {
        'teacher': teacher_obj,
        'marks_data': marks_data,
        'subject': teacher_obj.subject
    }
    
    return render(request, 'teacher_dashboard.html', context)


@login_required(login_url='teacher_login')
def enter_marks(request, student_id):
    """Teacher enters marks for a student"""
    try:
        teacher_obj = teacher.objects.get(user=request.user)
        student_obj = student.objects.get(id=student_id)
    except (teacher.DoesNotExist, student.DoesNotExist):
        raise Http404("Not found")
    
    # Verify teacher is accessing marks for their subject
    if not teacher_obj.subject:
        messages.error(request, 'No subject assigned.')
        return redirect('teacher_dashboard')
    
    mark = Marks.objects.filter(student=student_obj, subject=teacher_obj.subject).first()
    
    if request.method == 'POST':
        if mark:
            form = MarksUpdateForm(request.POST, instance=mark)
        else:
            form = MarksEntryForm(request.POST, teacher=teacher_obj)
        
        if form.is_valid():
            if not mark:
                form.instance.student = student_obj
                form.instance.subject = teacher_obj.subject
            form.save()
            messages.success(request, f'Marks saved for {student_obj.user.first_name}')
            return redirect('teacher_dashboard')
    else:
        if mark:
            form = MarksUpdateForm(instance=mark)
        else:
            form = MarksEntryForm(teacher=teacher_obj)
    
    context = {
        'form': form,
        'student': student_obj,
        'subject': teacher_obj.subject,
        'mark': mark
    }
    
    return render(request, 'enter_marks.html', context)


@login_required
def logout_view(request):
    """Logout user"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')
