from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.core.exceptions import ValidationError
from django import forms

from accounts.models import AppUser, Profile

UserModel = get_user_model()


class AppUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserModel
        fields = ['email', 'username']

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if AppUser.objects.filter(email=email).exists():
            raise ValidationError("An account with this email already exists.",
                                  code='exists_email'
                                  )
        return email


class AppUserChangeForm(UserChangeForm):
    class Meta:
        model = UserModel
        fields = '__all__'


class AdminUserCreationForm(AppUserCreationForm):
    class Meta(AppUserCreationForm.Meta):
        fields = ('username', 'email', 'is_staff', 'is_active')


class ProfileBaseForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = (
            'first_name',
            'last_name',
            'age',
            'profile_photo',
            'task',
        )

        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'e.g. John',
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'e.g. Doe',
            }),
            'age': forms.NumberInput(attrs={
                'min': 17,
                'placeholder': 'At least 17',
                'input mode': 'numeric',
            }),
            'profile_photo': forms.ClearableFileInput(attrs={
                'accept': 'image/*',
            }),
            'task': forms.SelectMultiple(attrs={
                'size': 5,
            }),
        }

        labels = {
            'first_name': 'First name',
            'last_name': 'Last name',
            'age': 'Age',
            'profile_photo': 'Profile photo',
            'task': 'Tasks to do',
        }

        help_texts = {
            'age': 'You must be at least 17 years old.',
            'profile_photo': 'Choose a photo for your profile.',
            'task': 'Select one or more tasks, that you want to do.',
        }
