from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView

from accounts.forms import AppUserCreationForm, ProfileBaseForm, AppUserLoginForm
from accounts.models import Profile
from common.mixins import CheckIsOwnerMixin

UserModel = get_user_model()


class RegisterAppUserView(CreateView):
    model = UserModel
    form_class = AppUserCreationForm
    template_name = 'accounts/register-page.html'
    success_url = reverse_lazy('accounts:login')


class LoginAppUserView(LoginView):
    form_class = AppUserLoginForm
    template_name = 'accounts/login-page.html'


class ProfileUpdateView(LoginRequiredMixin, CheckIsOwnerMixin, UpdateView):
    model = Profile
    form_class = ProfileBaseForm
    template_name = 'accounts/profile-edit-page.html'

    def get_object(self, queryset = None):
        profile, created = Profile.objects.get_or_create(user=self.request.user)

        return profile

    def get_success_url(self) -> str:
        return reverse(
            'accounts:details',
            kwargs={
                'pk': self.object.pk
            }
        )
