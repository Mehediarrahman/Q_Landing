from django.contrib import admin
from django.utils import timezone
from unfold.admin import ModelAdmin
from .models import Author, Category, Tag, Post, PostLike


@admin.register(Author)
class AuthorAdmin(ModelAdmin):
    list_display = ['name', 'email', 'created_at']
    search_fields = ['name', 'email']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['is_active']
    search_fields = ['name']


@admin.register(Tag)
class TagAdmin(ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Post)
class PostAdmin(ModelAdmin):
    list_display = ['title', 'category', 'author', 'is_published', 'published_at', 'likes_count', 'views_count']
    list_filter = ['is_published', 'category', 'author', 'published_at']
    search_fields = ['title', 'content', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    autocomplete_fields = ['category', 'tags', 'author']
    readonly_fields = ['likes_count', 'views_count', 'created_at', 'updated_at']
    fieldsets = (
        ('Content', {'fields': ['title', 'slug', 'content', 'excerpt', 'featured_image', 'featured_image_alt']}),
        ('Organization', {'fields': ['category', 'tags', 'author', 'reading_time']}),
        ('SEO', {'fields': ['meta_title', 'meta_description', 'canonical_url']}),
        ('Publishing', {'fields': ['is_published', 'is_featured', 'published_at']}),
        ('Stats', {'fields': ['likes_count', 'views_count']}),
    )
    actions = ['make_published', 'make_draft']

    def make_published(self, request, queryset):
        queryset.update(is_published=True, published_at=timezone.now())
    make_published.short_description = "Mark selected posts as published"

    def make_draft(self, request, queryset):
        queryset.update(is_published=False)
    make_draft.short_description = "Mark selected posts as draft"


@admin.register(PostLike)
class PostLikeAdmin(ModelAdmin):
    list_display = ['post', 'session_key', 'created_at']
    readonly_fields = ['post', 'session_key', 'created_at']
