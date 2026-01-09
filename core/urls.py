from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # About pages
    path('about/', views.about, name='about'),
    path('about/us/', views.about_us, name='about_us'),
    path('about/co-founders/', views.co_founders, name='co_founders'),
    path('about/teams/', views.teams, name='teams'),

    # Services
    path('services/', views.services, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),

    # Markets
    path('markets/', views.markets, name='markets'),
    path('markets/<slug:slug>/', views.market_detail, name='market_detail'),

    # Blog
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:category_slug>/', views.blog_category, name='blog_category'),
    path('blog/<slug:category_slug>/<slug:post_slug>/', views.blog_post, name='blog_post'),

    # Tags
    path('tags/', views.tags, name='tags'),
    path('tags/<slug:slug>/', views.tag_detail, name='tag_detail'),

    # Contact
    path('contact-us/', views.contact_us, name='contact_us'),

    # Terms of Use
    path('terms-of-use/', views.terms_of_use, name='terms_of_use'),
]
