from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    # Student URLs
    path('student/register/', views.student_register, name='student_register'),
    path('student/login/', views.student_login, name='student_login'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    
    # Teacher URLs
    path('teacher/register/', views.teacher_register, name='teacher_register'),
    path('teacher/login/', views.teacher_login, name='teacher_login'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/marks/<int:student_id>/', views.enter_marks, name='enter_marks'),
    
    # Logout
    path('logout/', views.logout_view, name='logout'),
]
