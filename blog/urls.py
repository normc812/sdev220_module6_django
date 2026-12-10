from django.urls import path
# views here means blog/views.py
from . import views

urlpatterns = [
    # Home page: list of published posts
    path('', views.post_list, name='post_list'),
    # One post, such as /post/3/
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    # Write a new post
    path('post/new/', views.post_new, name='post_new'),
    # Edit a post
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    # List of drafts
    path('drafts/', views.post_draft_list, name='post_draft_list'),
    # Publish a post
    path('post/<int:pk>/publish/', views.post_publish, name='post_publish'),
    # Delete a post
    path('post/<int:pk>/remove/', views.post_remove, name='post_remove'),
    # Write a comment on a post
    path('post/<int:pk>/comment/', views.add_comment_to_post, name='add_comment_to_post'),
    # Approve a comment
    path('comment/<int:pk>/approve/', views.comment_approve, name='comment_approve'),
    # Remove a comment
    path('comment/<int:pk>/remove/', views.comment_remove, name='comment_remove'),
]