from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    # <int:pk> captures a whole number from the URL, such as /post/3/, and passes it as pk
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
]