from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DetailView
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated

from accounts.forms import AppUserCreationForm, ProfileBaseForm, AppUserLoginForm
from accounts.models import Profile
from accounts.serializers import UserRegistrationSerializer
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

    def get_success_url(self):
        return reverse_lazy(
            'accounts:details',
            kwargs={
                'pk': self.request.user.pk
            }
        )


class ProfileDetailsView(LoginRequiredMixin, CheckIsOwnerMixin, DetailView):
    model = Profile
    template_name = 'accounts/profile-details-page.html'

    def get_object(self, queryset=None) -> Profile:
        profile, created = Profile.objects.select_related('user').get_or_create(
            user=self.request.user
        )

        return profile


class ProfileUpdateView(LoginRequiredMixin, CheckIsOwnerMixin, UpdateView):
    model = Profile
    form_class = ProfileBaseForm
    template_name = 'accounts/profile-edit-page.html'

    def get_success_url(self) -> str:
        return reverse(
            'accounts:details',
            kwargs={
                'pk': self.object.pk
            }
        )

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(user=self.request.user)

        return profile


class UserListCreateAPIView(ListCreateAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [IsAuthenticated]



