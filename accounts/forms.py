from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.core.exceptions import ValidationError

from accounts.models import AppUser

UserModel = get_user_model()


class AppUserCreationForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['email', 'username']

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if AppUser.objects.filter(email=email).exists():
            raise ValidationError("An account with this email already exists.",
                                  code='exists_email'
                                  )


class AppUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = UserModel
        fields = '__all__'
