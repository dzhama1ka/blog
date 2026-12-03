from django import forms
from .models import GuestbookEntry


class GuestbookForm(forms.ModelForm):

    class Meta:
        model = GuestbookEntry

        fields = [
            'full_name',
            'email',
            'text',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Ваше имя и фамилия',
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'example@mail.com',
            }),

            'text': forms.Textarea(attrs={
                'placeholder': 'Поделитесь впечатлениями или порекомендуйте музыку...',
                'rows': 5,
            }),
        }