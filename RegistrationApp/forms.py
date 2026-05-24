from django import forms
from .models import StudentRegistration


class StudentRegistrationForm(forms.ModelForm):


    class Meta:
        model = StudentRegistration
        exclude = ('username', 'plain_password', 'enrollment_number', 'user')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'input', 'id': 'first-name', 'placeholder': "First Name"}),
            'last_name': forms.TextInput(attrs={'class': 'input', 'id': 'last-name', 'placeholder': "Last Name"}),
            'courseApp': forms.Select(attrs={'class': 'input', 'id': 'courseApp-select'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'input', 'id': 'dob'}),
            'street': forms.TextInput(attrs={'class': 'input', 'id': 'street', 'placeholder': 'Street Address'}),
            'city': forms.TextInput(attrs={'class': 'input', 'id': 'city', 'placeholder': 'City'}),
            'country': forms.TextInput(attrs={'class': 'input', 'id': 'country', 'placeholder': 'Country'}),
            'mobile': forms.TextInput(attrs={'class': 'input','id': 'mobile','placeholder': 'Mobile Number'}),
            'email': forms.EmailInput(attrs={'class': 'input', 'id': 'email', 'placeholder': 'E-Mail'}),
            'profile_image': forms.FileInput(attrs={'accept': 'image/*','capture': 'environment','id': 'camera-input'
        }),
        }

