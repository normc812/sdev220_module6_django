"""
URL configuration for config project.
"""
from django.contrib import admin
from django.urls import path, include
# Import Django's built-in login and logout views
from django.contrib.auth import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Login page
    path('accounts/login/', views.LoginView.as_view(), name='login'),
    # Logout, then go back to the home page
    path('accounts/logout/', views.LogoutView.as_view(next_page='/'), name='logout'),
    # Send all other URLs to the blog app's urls.py
    path('', include('blog.urls')),
]