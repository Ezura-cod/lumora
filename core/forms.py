from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = [
            'bio',
            'favorite_books',
            'favorite_films',
            'favorite_thinkers'
        ]

        widgets = {
            'bio': forms.Textarea(attrs={
                'placeholder': 'Conte um pouco sobre você...',
                'rows': 4
            }),
            'favorite_books': forms.Textarea(attrs={
                'placeholder': 'Quais livros marcaram você?',
                'rows': 3
            }),
            'favorite_films': forms.Textarea(attrs={
                'placeholder': 'Quais filmes você aprecia?',
                'rows': 3
            }),
            'favorite_thinkers': forms.Textarea(attrs={
                'placeholder': 'Quais pensadores inspiram você?',
                'rows': 3
            })
        }
