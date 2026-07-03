from django.db import models
from django.db.models import Q
from django.http import JsonResponse
from django.utils import timezone
from django.views import View
from django.views.generic import ListView, DetailView
from .models import Post, PostLike


class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        return Post.objects.filter(is_published=True).select_related(
            'category', 'author'
        ).prefetch_related('tags').order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = None
        return context


class PostByCategoryView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        return Post.objects.filter(
            is_published=True, category__slug=self.kwargs['slug']
        ).select_related('category', 'author').prefetch_related('tags').order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category_name'] = self.kwargs['slug']
        return context


class PostByTagView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        return Post.objects.filter(
            is_published=True, tags__slug=self.kwargs['slug']
        ).select_related('category', 'author').prefetch_related('tags').order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag_name'] = self.kwargs['slug']
        return context


class PostByAuthorView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        return Post.objects.filter(
            is_published=True, author__slug=self.kwargs['slug']
        ).select_related('category', 'author').prefetch_related('tags').order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['author_name'] = self.kwargs['slug']
        return context


class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        Post.objects.filter(pk=obj.pk).update(views_count=models.F('views_count') + 1)
        obj.views_count += 1
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_posts'] = Post.objects.filter(
            is_published=True, category=context['post'].category
        ).exclude(pk=context['post'].pk)[:3]
        return context


class PostSearchView(ListView):
    model = Post
    template_name = 'blog/search_results.html'
    paginate_by = 12

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        if query:
            return Post.objects.filter(
                is_published=True
            ).filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            ).select_related('category', 'author').prefetch_related('tags').order_by('-published_at')
        return Post.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context


class LikeToggleView(View):
    http_method_names = ['post']

    def post(self, request, post_id):
        if not request.session.session_key:
            request.session.save()
        session_key = request.session.session_key
        like, created = PostLike.objects.get_or_create(
            post_id=post_id, session_key=session_key
        )
        if created:
            Post.objects.filter(pk=post_id).update(
                likes_count=models.F('likes_count') + 1
            )
        else:
            like.delete()
            Post.objects.filter(pk=post_id).update(
                likes_count=models.F('likes_count') - 1
            )
        likes_count = Post.objects.filter(pk=post_id).values_list(
            'likes_count', flat=True
        ).first()
        return JsonResponse({'liked': created, 'count': likes_count or 0})
