from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('explore/', views.explore, name='explore'),
    path('search/', views.search, name='search'),
    path('notifications/', views.notifications, name='notifications'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('post/<int:post_id>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:post_id>/delete/', views.post_delete, name='post_delete'),
    path('post/<int:post_id>/like/', views.like_toggle, name='like_toggle'),
    path('comment/<int:comment_id>/delete/', views.comment_delete, name='comment_delete'),
]