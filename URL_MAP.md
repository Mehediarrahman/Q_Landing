# URL MAP

## Core App URLs (`core/urls.py`)

```
/                                               → core.views.HomeView          [name='home']
/about/                                         → core.views.AboutView         [name='about']
/faq/                                           → core.views.FAQView           [name='faq']
/contact/                                       → core.views.ContactView       [name='contact']
/contact/success/                               → core.views.ContactSuccessView [name='contact_success']
/robots.txt                                     → core.views.RobotsView        [name='robots']
/sitemap.xml                                    → core.views.SitemapView       [name='sitemap']
```

## Blog App URLs (`blog/urls.py`)

```
/blog/                                          → blog.views.PostListView      [name='blog_home']
/blog/category/{slug}/                          → blog.views.PostByCategoryView [name='blog_category']
/blog/tag/{slug}/                               → blog.views.PostByTagView     [name='blog_tag']
/blog/author/{slug}/                            → blog.views.PostByAuthorView  [name='blog_author']
/blog/{slug}/                                   → blog.views.PostDetailView    [name='blog_detail']
/blog/search/                                   → blog.views.PostSearchView     [name='blog_search']
/blog/like/{post_id}/                           → blog.views.LikeToggleView     [name='blog_like']
/blog/feed/                                     → blog.views.BlogFeedView       [name='blog_feed']
```

## Project Root URLs (`config/urls.py`)

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('', include('blog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## SEO-Friendly URL Design

| Path | View | Notes |
|------|------|-------|
| `/` | Home | Landing page |
| `/about/` | About | Company info |
| `/faq/` | FAQ | General + Financial questions |
| `/faq/#general` | FAQ | Anchor for General section |
| `/faq/#financial` | FAQ | Anchor for Financial section |
| `/contact/` | Contact | Form page |
| `/blog/` | Blog Home | All posts, paginated |
| `/blog/category/insights/` | Category | Insights posts |
| `/blog/category/strategy/` | Category | Strategy posts |
| `/blog/category/updates/` | Category | Updates posts |
| `/blog/category/qx-academy/` | Category | Academy posts |
| `/blog/understand-digital-options/` | Detail | Single post |
| `/blog/search/?q=keyword` | Search | Full-text search |
| `/robots.txt` | Robots | SEO |
| `/sitemap.xml` | Sitemap | SEO |

## Redirect Rules

- `/index.html` → `/` (301)
- `/en/` → `/` (since this is the English version; multi-language later)
- All old WordPress blog URLs preserve slug structure

## Canonical URLs

Each page template renders a canonical URL based on:
- `Seo.canonical_url` if set, else
- `request.build_absolute_uri(request.path)`
