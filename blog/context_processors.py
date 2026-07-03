from .models import Category, Post


def blog_categories(request):
    return {
        'blog_categories': Category.objects.filter(is_active=True),
        'recent_posts': Post.objects.filter(is_published=True).order_by('-published_at')[:5],
    }
