from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin, UserManager
from django.contrib.auth.validators import ASCIIUsernameValidator
from django.core.validators import EmailValidator
from django.db import models


class AppUser(AbstractBaseUser, PermissionsMixin):

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]

    username = models.CharField(
        max_length=100,
        unique=True,
        help_text=(
            "Username should be 100 characters or less (required)."
            "Use letters, digits and permitted symbols: @.+-_"
        ),
        validators=[ASCIIUsernameValidator()],
        error_messages={
            "unique": "That username already exists."
        }
    )

    email = models.EmailField(
        unique=True,
        validators=[EmailValidator()],
        error_messages={
            "unique": "Please, enter valid email."
        }
    )

    is_staff = models.BooleanField(
        default=False,
        help_text="If it is TRUE, gives the user permission to login as admin."
    )

    is_active = models.BooleanField(
        default=True,
        help_text="If it is TRUE, user account is active. Use FALSE,"
                  "if you want to deactivate the account, instead of delete."
    )

    creation_date = models.DateTimeField(
        auto_now_add=True
    )

    objects = UserManager()

    def clean(self):
        super().clean()
        self.email = self.__class__.objects.normalize_email(self.email)

    def __repr__(self):
        return self.email
