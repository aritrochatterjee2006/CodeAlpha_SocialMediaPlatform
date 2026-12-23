from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from .forms import RegisterForm, ProfileForm
from posts.models import Notification


def register(request):
    if request.user.is_authenticated:
        return redirect('feed')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request, username):
    profile_user = get_object_or_404(User.objects.select_related('profile'), username=username)
    posts = (
        profile_user.posts
        .select_related('author__profile')
        .prefetch_related('likes', 'comments')
    )
    is_following = request.user.profile.following.filter(id=profile_user.profile.id).exists()
    return render(request, 'accounts/profile.html', {
        'profile_user': profile_user,
        'posts': posts,
        'is_following': is_following,
    })


@login_required
@require_POST
def follow_toggle(request, username):
    target = get_object_or_404(User, username=username)
    if target != request.user:
        me = request.user.profile
        if me.following.filter(id=target.profile.id).exists():
            me.following.remove(target.profile)
            Notification.objects.filter(
                recipient=target, actor=request.user, kind=Notification.FOLLOW
            ).delete()
        else:
            me.following.add(target.profile)
            Notification.objects.get_or_create(
                recipient=target, actor=request.user, kind=Notification.FOLLOW
            )
    return redirect('profile', username=username)

@login_required
def edit_profile(request):
    form = ProfileForm(request.POST or None, request.FILES or None, instance=request.user.profile)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('profile', username=request.user.username)
    return render(request, 'accounts/edit_profile.html', {'form': form})