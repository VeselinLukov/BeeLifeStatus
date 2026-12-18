from django.contrib.auth.views import LogoutView
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenBlacklistView

from accounts.views import RegisterAppUserView, LoginAppUserView, ProfileUpdateView, ProfileDetailsView, \
    UserListCreateAPIView

app_name = 'accounts'
urlpatterns = [
    path('create-user/', UserListCreateAPIView.as_view(), name='users-list-create'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/blacklist/', TokenBlacklistView.as_view(), name='token_blacklist'),
    path('register/', RegisterAppUserView.as_view(), name='register'),
    path('login/', LoginAppUserView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/<int:pk>/', include([
        path('', ProfileDetailsView.as_view(), name='details'),
        path('edit/', ProfileUpdateView.as_view(), name='edit'),
    ])),
]
