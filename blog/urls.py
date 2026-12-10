from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),  # added a new URL pattern for the post_detail view, 
    # which takes an integer primary key (pk) as a parameter
    
]