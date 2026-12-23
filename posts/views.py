from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme
from django.db.models import Q
from .forms import PostForm, CommentForm
from .models import Post, Comment, Notification


def _post_queryset():
    return Post.objects.select_related('author__profile').prefetch_related('likes', 'comments')


def _suggestions(user):
    following_ids = user.profile.following.values_list('user_id', flat=True)
    return (
        User.objects.exclude(id=user.id)
        .exclude(id__in=following_ids)
        .select_related('profile')
        .order_by('-date_joined')[:5]
    )


@login_required
def feed(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('feed')
    else:
        form = PostForm()

    followed_users = request.user.profile.following.values_list('user', flat=True)
    posts = _post_queryset().filter(Q(author=request.user) | Q(author__in=followed_users))
    return render(request, 'posts/feed.html', {
        'form': form, 'posts': posts, 'page_title': 'Your Feed',
        'suggestions': _suggestions(request.user),
    })


@login_required
def explore(request):
    return render(request, 'posts/feed.html', {
        'posts': _post_queryset(), 'page_title': 'Explore',
        'suggestions': _suggestions(request.user),
    })


@login_required
def post_detail(request, post_id):
    post = get_object_or_404(_post_queryset(), id=post_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            if post.author != request.user:
                Notification.objects.create(
                    recipient=post.author, actor=request.user,
                    kind=Notification.COMMENT, post=post,
                )
            return redirect('post_detail', post_id=post.id)
    else:
        form = CommentForm()

    comments = post.comments.select_related('author')
    return render(request, 'posts/post_detail.html', {
        'post': post, 'form': form, 'comments': comments,
    })


@login_required
def post_edit(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('post_detail', post_id=post.id)
    return render(request, 'posts/post_edit.html', {'form': form, 'post': post})


@login_required
@require_POST
def post_delete(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    return redirect('feed')


@login_required
@require_POST
def comment_delete(request, comment_id):
    comment = get_object_or_404(Comment.objects.select_related('post'), id=comment_id)
    if request.user not in (comment.author, comment.post.author):
        raise PermissionDenied
    post_id = comment.post_id
    comment.delete()
    return redirect('post_detail', post_id=post_id)


@login_required
@require_POST
def like_toggle(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
        Notification.objects.filter(
            recipient=post.author, actor=request.user, kind=Notification.LIKE, post=post
        ).delete()
    else:
        post.likes.add(request.user)
        if post.author != request.user:
            Notification.objects.get_or_create(
                recipient=post.author, actor=request.user, kind=Notification.LIKE, post=post
            )

    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('feed')


@login_required
def search(request):
    q = request.GET.get('q', '').strip()
    users, posts = [], []
    if q:
        users = User.objects.filter(username__icontains=q).select_related('profile')[:10]
        posts = _post_queryset().filter(content__icontains=q)[:30]
    return render(request, 'posts/search.html', {'q': q, 'users': users, 'posts': posts})


@login_required
def notifications(request):
    items = list(request.user.notifications.select_related('actor', 'post'))[:50]
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'posts/notifications.html', {'items': items})