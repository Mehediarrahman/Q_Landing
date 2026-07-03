from django.urls import path
from .views import (
    PostListView,
    PostByCategoryView,
    PostByTagView,
    PostByAuthorView,
    PostDetailView,
    PostSearchView,
    LikeToggleView,
)

urlpatterns = [
    path('blog/', PostListView.as_view(), name='blog_home'),
    path('blog/category/<slug:slug>/', PostByCategoryView.as_view(), name='blog_category'),
    path('blog/tag/<slug:slug>/', PostByTagView.as_view(), name='blog_tag'),
    path('blog/author/<slug:slug>/', PostByAuthorView.as_view(), name='blog_author'),
    path('blog/<slug:slug>/', PostDetailView.as_view(), name='blog_detail'),
    path('blog/all-articles/', PostListView.as_view(), name='blog_all_articles'),
    path('blog/search/', PostSearchView.as_view(), name='blog_search'),
    path('blog/like/<int:post_id>/', LikeToggleView.as_view(), name='blog_like'),
]
