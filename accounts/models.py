from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin, UserManager
from django.contrib.auth.validators import ASCIIUsernameValidator
from django.core.validators import EmailValidator, MinLengthValidator, MinValueValidator
from django.db import models

from tasks.models import Task


"""
A signal after a profile creation should be appeared.
"""


class AppUser(AbstractBaseUser, PermissionsMixin):
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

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

    def __str__(self):
        return self.username

    def __repr__(self):
        return self.email


class Profile(models.Model):
    user = models.OneToOneField(
        to=AppUser,
        on_delete=models.CASCADE,
        primary_key=True,
    )

    first_name = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        validators=[
            MinLengthValidator(2)
        ],
    )

    last_name = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        validators=[
            MinLengthValidator(2)
        ]
    )

    age = models.PositiveIntegerField(
        blank=True,
        null=True,
        validators=[
            MinValueValidator(17)
        ]
    )

    profile_photo = models.URLField(
        blank=True,
        null=True
    )

    task = models.ManyToManyField(
        to=Task,
        blank=True,
        related_name='task'
    )

    def __str__(self):
        return self.user.username
    
