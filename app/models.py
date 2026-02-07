from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.name} ({self.code})"
    
    class Meta:
        ordering = ['name']


class teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    subject = models.OneToOneField(subject, on_delete=models.SET_NULL, null=True)
    employee_id = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.user.first_name} - {self.subject.name if self.subject else 'No Subject'}"
    
    class Meta:
        ordering = ['user__first_name']


class student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, unique=True)
    class_field = models.CharField(max_length=50, blank=True)
    phone = models.CharField(max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} ({self.roll_number})"
    
    @property
    def average_marks(self):
        """Calculate average marks across all subjects"""
        marks = Marks.objects.filter(student=self)
        if not marks.exists():
            return 0
        total = sum(m.marks for m in marks)
        return round(total / marks.count(), 2)
    
    class Meta:
        ordering = ['roll_number']


class Marks(models.Model):
    student = models.ForeignKey(student, on_delete=models.CASCADE, related_name='marks_set')
    subject = models.ForeignKey(subject, on_delete=models.CASCADE)
    marks = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    grade = models.CharField(max_length=2, blank=True)
    date_entered = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.name}: {self.marks}"
    
    def calculate_grade(self):
        """Calculate grade based on marks"""
        if self.marks >= 90:
            return 'A+'
        elif self.marks >= 80:
            return 'A'
        elif self.marks >= 70:
            return 'B'
        elif self.marks >= 60:
            return 'C'
        elif self.marks >= 50:
            return 'D'
        else:
            return 'F'
    
    def save(self, *args, **kwargs):
        self.grade = self.calculate_grade()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-date_updated']
        unique_together = ('student', 'subject')