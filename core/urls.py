
from django.urls import path, include
from . import views

urlpatterns = [
    # Autenticação
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', views.register, name='register'),

    # Publicações
    path('post/create/', views.create_post, name='create_post'),
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),

    # Comentários
    path(
        'posts/<int:post_id>/comment/',
        views.add_comment,
        name='add_comment'
    ),

    # Página inicial
    path('', views.home, name='home'),

    # Perfis
    path('create-profile/', views.create_profile, name='create_profile'),
    path('profile/<str:username>/', views.profile_detail, name='profile_detail'),

    # Seguidores
    path(
        'profile/<str:username>/follow/',
        views.toggle_follow,
        name='toggle_follow'
    ),
]
