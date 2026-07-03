from django.contrib import admin
from core.models import (
    SiteSettings, SocialLink, Language, NavItem, SEO,
    Feature, Step, Review, FAQCategory, FAQ,
    ContactMessage, AboutSection,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = [
        ('Branding', {'fields': ['site_name', 'site_description', 'logo', 'favicon', 'og_image']}),
        ('Content', {'fields': ['address', 'email', 'phone', 'copyright_text']}),
        ('Verification', {'fields': ['google_analytics_id', 'yandex_verification', 'interkassa_verification']}),
    ]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ['platform', 'url', 'order', 'is_active']
    search_fields = ['platform', 'url']


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'is_active', 'order']


@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ['label', 'url', 'parent', 'order', 'is_active']
    list_filter = ['is_active']


@admin.register(SEO)
class SEOAdmin(admin.ModelAdmin):
    list_display = ['page', 'meta_title', 'noindex']
    search_fields = ['page', 'meta_title']


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_filter = ['is_active']


@admin.register(Step)
class StepAdmin(admin.ModelAdmin):
    list_display = ['number', 'title', 'order']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user_name', 'rating', 'earned_amount', 'date', 'is_featured']
    list_filter = ['rating', 'is_featured', 'is_active']


@admin.register(FAQCategory)
class FAQCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ['section_key', 'title', 'order']
