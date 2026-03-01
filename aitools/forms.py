from django import forms
from .models import AITool, Category


class AIToolForm(forms.ModelForm):
    """Form for creating/editing AI tools."""

    class Meta:
        model = AITool
        fields = ['name', 'company', 'category', 'description', 'website', 'logo_url', 'is_trending', 'rating']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. ChatGPT',
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. OpenAI',
            }),
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Describe the AI tool...',
                'rows': 5,
            }),
            'website': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://...',
            }),
            'logo_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://... (logo image URL)',
            }),
            'is_trending': forms.CheckboxInput(attrs={
                'class': 'form-checkbox',
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': '0',
                'max': '5',
                'step': '0.1',
            }),
        }
