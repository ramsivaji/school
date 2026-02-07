from django.contrib import admin
from .models import student, teacher, subject, Marks


@admin.register(subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name', 'code']
    ordering = ['name']


@admin.register(student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'user', 'class_field', 'created_at']
    search_fields = ['roll_number', 'user__first_name', 'user__email']
    list_filter = ['class_field', 'created_at']
    ordering = ['roll_number']


@admin.register(teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'subject', 'employee_id', 'created_at']
    search_fields = ['employee_id', 'user__first_name', 'user__email']
    list_filter = ['subject', 'created_at']
    ordering = ['user__first_name']


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'marks', 'grade', 'date_updated']
    search_fields = ['student__roll_number', 'subject__name']
    list_filter = ['subject', 'grade', 'date_updated']
    readonly_fields = ['grade', 'date_entered', 'date_updated']
    ordering = ['-date_updated']    
