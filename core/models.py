from django.db import models


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=255)
    site_description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='logo/', blank=True)
    favicon = models.ImageField(upload_to='favicon/', blank=True)
    og_image = models.ImageField(upload_to='seo/', blank=True)
    address = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    copyright_text = models.CharField(max_length=500, blank=True)
    google_analytics_id = models.CharField(max_length=50, blank=True)
    yandex_verification = models.CharField(max_length=100, blank=True)
    interkassa_verification = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name


class SocialLink(models.Model):
    PLATFORM_CHOICES = [
        ('facebook', 'Facebook'),
        ('instagram', 'Instagram'),
        ('telegram', 'Telegram'),
        ('twitter', 'Twitter'),
        ('youtube', 'Youtube'),
    ]
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES)
    url = models.URLField(max_length=500)
    follower_count = models.CharField(max_length=50, blank=True)
    icon_class = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.platform}"


class Language(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class NavItem(models.Model):
    label = models.CharField(max_length=100)
    url = models.CharField(max_length=500)
    is_external = models.BooleanField(default=False)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.label


class SEO(models.Model):
    page = models.CharField(max_length=100, unique=True)
    meta_title = models.CharField(max_length=255)
    meta_description = models.TextField(max_length=500)
    meta_keywords = models.TextField(max_length=500, blank=True)
    canonical_url = models.CharField(max_length=500, blank=True)
    og_title = models.CharField(max_length=255, blank=True)
    og_description = models.TextField(max_length=500, blank=True)
    og_image = models.ImageField(upload_to='seo/', blank=True)
    twitter_title = models.CharField(max_length=255, blank=True)
    twitter_description = models.TextField(max_length=500, blank=True)
    twitter_image = models.ImageField(upload_to='seo/', blank=True)
    schema_markup = models.JSONField(blank=True, null=True)
    noindex = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"SEO - {self.page}"


class Feature(models.Model):
    icon_class = models.CharField(max_length=100)
    title = models.CharField(max_length=255)
    description = models.TextField()
    button_text = models.CharField(max_length=100)
    button_url = models.CharField(max_length=500)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Step(models.Model):
    number = models.IntegerField()
    title = models.CharField(max_length=255)
    description = models.TextField()
    icon_svg = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Step {self.title}"


class Review(models.Model):
    user_name = models.CharField(max_length=255)
    date = models.DateField()
    earned_amount = models.CharField(max_length=50)
    rating = models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])
    text = models.TextField()
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.user_name


class FAQCategory(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    icon_svg = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = "FAQ Categories"
        ordering = ['order']

    def __str__(self):
        return self.name


class FAQ(models.Model):
    category = models.ForeignKey(FAQCategory, on_delete=models.CASCADE, related_name='faqs')
    question = models.TextField()
    answer = models.TextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['category__order', 'order']
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question[:50]


class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=500, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class AboutSection(models.Model):
    section_key = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=500)
    subtitle = models.TextField(blank=True)
    content = models.TextField(blank=True)
    image = models.ImageField(upload_to='about/', blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "About Sections"

    def __str__(self):
        return self.content
