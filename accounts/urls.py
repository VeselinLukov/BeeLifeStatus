from django.contrib.auth.views import LogoutView
from django.urls import path, include

from accounts.views import RegisterAppUserView, LoginAppUserView, ProfileUpdateView, ProfileDetailsView

app_name = 'accounts'
urlpatterns = [
    path('register/', RegisterAppUserView.as_view(), name='register'),
    path('login/', LoginAppUserView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/<int:pk>/', include([
        path('', ProfileDetailsView.as_view(), name='details'),
        path('edit/', ProfileUpdateView.as_view(), name='edit'),
    ])),
]
