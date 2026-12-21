# Create your views here.

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Thought, Post, Profile
from .forms import ProfileForm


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


@login_required
def create_profile(request):

    if hasattr(request.user, 'profile'):
        return redirect('home')

    if request.method == 'POST':
        form = ProfileForm(request.POST)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            return redirect('home')

    else:
        form = ProfileForm()

    return render(request, 'core/create_profile.html', {
        'form': form
    })


def profile_detail(request, username):
    profile = get_object_or_404(
        Profile.objects.select_related('user'),
        user__username=username
    )

    return render(request, 'core/profile_detail.html', {
        'profile': profile
    })
