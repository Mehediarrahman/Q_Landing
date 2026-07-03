from django.views.generic.base import TemplateView
from django.views.generic.edit import FormView
from django.contrib import messages

from core.models import (
    Feature, Step, Review, FAQ, FAQCategory,
    AboutSection,
)
from core.forms import ContactForm


class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['features'] = Feature.objects.filter(is_active=True)
        context['steps'] = Step.objects.all()
        context['reviews'] = Review.objects.filter(is_active=True)[:6]
        context['faqs'] = FAQ.objects.filter(is_active=True)[:6]
        context['faq_categories'] = FAQCategory.objects.all()
        return context


class ReviewsListView(TemplateView):
    template_name = 'core/reviews.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = Review.objects.filter(is_active=True)
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sections'] = AboutSection.objects.all()
        return context


class FAQView(TemplateView):
    template_name = 'core/faq.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['faq_categories'] = FAQCategory.objects.prefetch_related('faqs')
        return context


class ContactView(FormView):
    form_class = ContactForm
    template_name = 'core/contact.html'
    success_url = '/contact/success/'

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Your message has been sent successfully.')
        return super().form_valid(form)


class ContactSuccessView(TemplateView):
    template_name = 'core/contact_success.html'


class RobotsView(TemplateView):
    template_name = 'robots.txt'
    content_type = 'text/plain'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_url'] = self.request.build_absolute_uri('/')
        return context


class SitemapView(TemplateView):
    template_name = 'sitemap.xml'
    content_type = 'application/xml'
