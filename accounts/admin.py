from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

from accounts.forms import AppUserChangeForm, AdminUserCreationForm
from accounts.models import Profile

UserModel = get_user_model()


@admin.register(UserModel)
class UserModelAdmin(UserAdmin):
    form = AppUserChangeForm
    add_form = AdminUserCreationForm
    list_display = ("username", "email", "is_staff", "is_active", "creation_date")
    list_filter = ("is_staff", "is_superuser", "is_active", "groups")
    search_fields = ("username", "email", "profile__first_name", "profile__last_name")
    ordering = ("email",)
    filter_horizontal = ("groups", "user_permissions",)
    readonly_fields = ("creation_date", "last_login")
    fieldsets = (
        (None, {"fields": ("username", "email", "password")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "creation_date")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "password1", "password2",
                           "is_staff", "is_active"),
            },
        ),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'first_name', 'last_name', 'age']
    search_fields = ['user__username', 'user__email', 'first_name', 'last_name']
    list_select_related = ['user']
    filter_horizontal = ['task']

