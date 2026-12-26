
# Create your views here.

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Thought, Post, Profile, Follow, Comment
from .forms import ProfileForm, PostForm, CommentForm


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

    comments = post.comments.select_related(
        'author'
    ).order_by('created_at')

    form = CommentForm()

    return render(request, 'core/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)

        comment.post = post
        comment.author = request.user

        comment.save()

        return redirect('post_detail', post_id=post.id)

    comments = post.comments.select_related(
        'author'
    ).order_by('created_at')

    return render(request, 'core/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })


@login_required
def create_post(request):

    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect('post_detail', post_id=post.id)

    else:
        form = PostForm()

    return render(request, 'core/create_post.html', {
        'form': form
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

    followers_count = Follow.objects.filter(
        following=profile.user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile.user
    ).count()

    is_following = False

    if request.user.is_authenticated:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=profile.user
        ).exists()

    return render(request, 'core/profile_detail.html', {
        'profile': profile,
        'followers_count': followers_count,
        'following_count': following_count,
        'is_following': is_following
    })


@login_required
@require_POST
def toggle_follow(request, username):

    target_user = get_object_or_404(
        User,
        username=username
    )

    if request.user == target_user:
        return redirect('profile_detail', username=username)

    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=target_user
    )

    if not created:
        follow.delete()

    return redirect('profile_detail', username=username)


def register(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            return redirect('create_profile')

    else:
        form = UserCreationForm()

    return render(request, 'core/register.html', {
        'form': form
    })
