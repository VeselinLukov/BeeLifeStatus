from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from django.core.exceptions import ValidationError

from accounts.models import AppUser, Profile

UserModel = get_user_model()


class AppUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserModel
        fields = ['username', 'email']

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if AppUser.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.",
                                  code='exists_email'
                                  )
        return email

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        if AppUser.objects.filter(username__iexact=username).exists():
            raise ValidationError("An account with this username already exists.",
                                  code='exists_username'
                                  )
        return username


class AppUserChangeForm(UserChangeForm):
    class Meta:
        model = UserModel
        fields = '__all__'


class AppUserLoginForm(AuthenticationForm):
    username = forms.EmailField(
        widget=forms.TextInput(
            attrs={'autofocus': True})
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'current-password'})
    )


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
