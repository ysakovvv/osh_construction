from django import forms
from django.utils import timezone
from .models import Order, Profile
from django.contrib.auth.models import User


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['address', 'phone', 'date', 'comment']
        widgets = {
            'date': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Дарегиңизди жазыңыз (мис: Курманжан Датка көч., 15)'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '0777 123 456'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Кошумча маалымат...'
            })
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        numbers = ''.join(filter(str.isdigit, phone))

        if len(numbers) != 9 and len(numbers) != 10:
            raise forms.ValidationError('Телефон номери 9 же 10 сандан турушу керек')

        return phone

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date < timezone.now():
            raise forms.ValidationError('Өткөн убакытты тандай албайсыз')
        return date


# ==================== ПРОФИЛЬ ФОРМАЛАРЫ ====================

class UserUpdateForm(forms.ModelForm):
    """Колдонуучунун негизги маалыматтарын оңдоо"""
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Колдонуучу аты'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Электрондук почта'}),
        }


class ProfileUpdateForm(forms.ModelForm):
    """Профиль маалыматтарын оңдоо"""

    class Meta:
        model = Profile
        fields = ['phone', 'address', 'avatar', 'bio', 'birth_date', 'telegram', 'instagram']
        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '0777 123 456'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Дарегиңиз (мис: Курманжан Датка көч., 15)'
            }),
            'avatar': forms.FileInput(attrs={
                'class': 'form-control-file'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Өзүңүз жөнүндө кыскача...'
            }),
            'birth_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'telegram': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '@username'
            }),
            'instagram': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '@username'
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            numbers = ''.join(filter(str.isdigit, phone))
            if len(numbers) != 9 and len(numbers) != 10 and numbers:
                raise forms.ValidationError('Телефон номери 9 же 10 сандан турушу керек')
        return phone


from .models import Order


class OrderEditForm(forms.ModelForm):
    """Заказды өзгөртүү формасы"""

    class Meta:
        model = Order
        fields = ['address', 'phone', 'date', 'comment']
        widgets = {
            'date': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Дарегиңизди жазыңыз'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '0777 123 456'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Кошумча маалымат...'
            })
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        numbers = ''.join(filter(str.isdigit, phone))
        if len(numbers) != 9 and len(numbers) != 10:
            raise forms.ValidationError('Телефон номери 9 же 10 сандан турушу керек')
        return phone

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date < timezone.now():
            raise forms.ValidationError('Өткөн убакытты тандай албайсыз')
        return date