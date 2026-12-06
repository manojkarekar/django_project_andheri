from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomRegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Email Address",
        help_text="We'll never share your email with anyone else.",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "you@example.com",
            "autocomplete": "email",
        })
    )
    password1 = forms.CharField(
        label="Password",
        help_text="Must be at least 8 characters long.",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter a strong password",
            "autocomplete": "new-password",
        })
    )
    password2 = forms.CharField(
        label="Confirm Password",
        help_text="Enter the same password as before, for verification.",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Re-enter your password",
            "autocomplete": "new-password",
        })
    )

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]
        
        labels = {
            "username": "Choose a Username",
            "first_name": "First Name",
            "last_name": "Last Name",
        }
        
        help_texts = {
            "username": "Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.",
        }
        
        widgets = {
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g. johndoe123",
                "autocomplete": "username",
            }),
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your first name",
                "autocomplete": "given-name",
            }),
            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your last name",
                "autocomplete": "family-name",
            }),
        }
