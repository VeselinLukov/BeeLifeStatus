from django.contrib.auth.views import LogoutView
from django.urls import path

from accounts.views import RegisterAppUserView, LoginAppUserView

app_name = 'accounts'
urlpatterns = [
    path('register/', RegisterAppUserView.as_view(), name='register'),
    path('login/', LoginAppUserView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
