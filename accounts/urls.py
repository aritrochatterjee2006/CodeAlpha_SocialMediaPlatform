from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('edit/', views.edit_profile, name='edit_profile'),
    path('<str:username>/follow/', views.follow_toggle, name='follow_toggle'),
    path('<str:username>/', views.profile, name='profile'),
]