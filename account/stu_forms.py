from django import forms
from .models import Student, Course

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['student', 'title', 'fee']
        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-select'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course title'
            }),
            'fee': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course fee',
                'min': '0'
            }),
        }
