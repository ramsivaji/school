from django import forms
from django.contrib.auth.models import User
from .models import student, teacher, Marks, subject


class StudentRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }), label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm Password'
    }), label="Confirm Password")
    first_name = forms.CharField(max_length=100, label="Full Name", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Full Name'
    }))

    class Meta:
        model = student
        fields = ['roll_number', 'first_name', 'class_field', 'phone']
        widgets = {
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Roll Number'
            }),
            'class_field': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Class (e.g., 10-A)'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        
        if password and len(password) < 6:
            raise forms.ValidationError("Password must be at least 6 characters.")

        return cleaned_data


class TeacherRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }), label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm Password'
    }), label="Confirm Password")
    first_name = forms.CharField(max_length=100, label="Full Name", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Full Name'
    }))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email Address'
    }))

    class Meta:
        model = teacher
        fields = ['employee_id', 'first_name', 'email', 'subject', 'phone']
        widgets = {
            'employee_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Employee ID'
            }),
            'subject': forms.Select(attrs={
                'class': 'form-select'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        
        if password and len(password) < 6:
            raise forms.ValidationError("Password must be at least 6 characters.")

        return cleaned_data


class MarksEntryForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['student', 'subject', 'marks']
        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-select'
            }),
            'subject': forms.Select(attrs={
                'class': 'form-select'
            }),
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'type': 'number',
                'placeholder': 'Enter marks (0-100)'
            })
        }

    def __init__(self, *args, **kwargs):
        teacher_obj = kwargs.pop('teacher', None)
        super().__init__(*args, **kwargs)
        
        if teacher_obj and teacher_obj.subject:
            # Only allow selecting the teacher's subject
            self.fields['subject'].queryset = subject.objects.filter(id=teacher_obj.subject.id)
            self.fields['subject'].widget = forms.HiddenInput()


class MarksUpdateForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['marks']
        widgets = {
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'type': 'number',
                'placeholder': 'Enter marks (0-100)'
            })
        }


class StudentLoginForm(forms.Form):
    identifier = forms.CharField(max_length=254, label="Roll Number or Email", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Roll number or email'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }), label="Password")


class TeacherLoginForm(forms.Form):
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email Address'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }), label="Password")
