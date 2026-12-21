from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),
    path('create-profile/', views.create_profile, name='create_profile'),
    path('profile/<str:username>/', views.profile_detail, name='profile_detail'),
]
