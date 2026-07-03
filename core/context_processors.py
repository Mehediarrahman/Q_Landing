from core.models import SiteSettings, NavItem, SocialLink, Language


def site_settings(request):
    return {'site_settings': SiteSettings.objects.first()}


def navigation(request):
    return {'nav_items': NavItem.objects.filter(is_active=True, parent__isnull=True)}


def footer_data(request):
    social_links = SocialLink.objects.filter(is_active=True)[:10]
    languages = Language.objects.filter(is_active=True)
    return {
        'social_links': social_links,
        'languages': languages,
    }
