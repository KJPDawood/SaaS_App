from django.urls import path
from .views import (
    RegisterView, UserListView, UserDetailView,
    UserProfileView, ChangePasswordView,
    PasswordResetRequestView, PasswordResetConfirmView,
    VerifyEmailView, ResendVerificationEmailView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('user-management/profile/', UserProfileView.as_view(), name='user-profile'),
    path('user-management/change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('auth/password-reset/', PasswordResetRequestView.as_view(), name='password-reset'),
    path('auth/password-reset-confirm/', PasswordResetConfirmView.as_view(), name='password-reset-confirm'),
    path('auth/email-verify/<str:uid>/<str:token>/', VerifyEmailView.as_view(), name='email-verify'),
    path('auth/email-resend/', ResendVerificationEmailView.as_view(), name='email-resend'),
]