from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),  # added a new URL pattern for the post_detail view, 
    # which takes an integer primary key (pk) as a parameter
    
    # Page for writing a new post
    path('post/new/', views.post_new, name='post_new'),
    # Page for editing an existing post, such as /post/3/edit/
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    
]