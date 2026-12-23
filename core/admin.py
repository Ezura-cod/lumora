# Register your models here.

from django.contrib import admin
from .models import Thought, Post, Profile, Follow


@admin.register(Thought)
class ThoughtAdmin(admin.ModelAdmin):
    list_display = ('content', 'author', 'created_at')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'updated_at')
    search_fields = ('title', 'content', 'author__username')
    list_filter = ('created_at', 'updated_at')
    ordering = ('-created_at',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at')
    search_fields = ('user__username',)


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ('follower', 'following', 'created_at')
    search_fields = (
        'follower__username',
        'following__username',
    )
    list_filter = ('created_at',)

