from django.urls import path

from core.views import (
    HomeView, AboutView, FAQView, ContactView,
    ContactSuccessView, RobotsView, SitemapView,
    ReviewsListView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('faq/', FAQView.as_view(), name='faq'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('contact/success/', ContactSuccessView.as_view(), name='contact_success'),
    path('robots.txt', RobotsView.as_view(), name='robots'),
    path('sitemap.xml', SitemapView.as_view(), name='sitemap'),
    path('reviews/', ReviewsListView.as_view(), name='reviews_list'),
]
