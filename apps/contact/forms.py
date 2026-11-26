
from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):

    class Meta:
        model = Enquiry

        fields = [
            'name',
            'email',
            'phone',
            'subject',
            'message',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your full name',
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Your email address',
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'Your phone number (optional)',
            }),

            'subject': forms.TextInput(attrs={
                'placeholder': 'What is your enquiry about?',
            }),

            'message': forms.Textarea(attrs={
                'placeholder': 'Tell us about your project...',
                'rows': 5,
            }),
        }
