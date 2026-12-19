from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Thought, Post


@admin.register(Thought)
class ThoughtAdmin(admin.ModelAdmin):
    list_display = ('content', 'author', 'created_at')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'updated_at')

    search_fields = ('title', 'content', 'author__username')

    list_filter = ('created_at', 'updated_at')

    ordering = ('-created_at',)
