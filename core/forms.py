from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ContentSuggestion


class UserRegisterForm(UserCreationForm):
    """Custom user registration form with email"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add custom styling classes
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({
                'class': 'form-input'
            })


class ContentSuggestionForm(forms.ModelForm):
    """Form for users to suggest content edits"""
    class Meta:
        model = ContentSuggestion
        fields = ['suggested_value', 'suggestion_reason']
        widgets = {
            'suggested_value': forms.Textarea(attrs={
                'rows': 8,
                'class': 'form-input',
                'placeholder': 'Enter your suggested content here...'
            }),
            'suggestion_reason': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-input',
                'placeholder': 'Explain why this change should be made...'
            }),
        }
        labels = {
            'suggested_value': 'Suggested Content',
            'suggestion_reason': 'Reason for Change',
        }
