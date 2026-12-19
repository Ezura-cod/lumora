from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, get_object_or_404
from .models import Thought, Post


def home(request):
    thought = Thought.objects.order_by('-created_at').first()

    posts = Post.objects.select_related('author').order_by('-created_at')

    return render(request, 'core/home.html', {
        'thought': thought,
        'posts': posts
    })


def post_detail(request, post_id):
    post = get_object_or_404(
        Post.objects.select_related('author'),
        id=post_id
    )

    return render(request, 'core/post_detail.html', {
        'post': post
    })


