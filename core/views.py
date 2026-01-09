from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from .models import (
    StaticPage, Team, Person, Market, Service,
    BlogCategory, BlogPost, ContactSubmission, Tag
)
from .forms import ContactForm


def get_published_filter():
    """발행된 콘텐츠만 필터링하는 기본 조건"""
    return {'status': 'published'}


def home(request):
    """홈페이지"""
    services = Service.objects.filter(**get_published_filter())[:6]
    markets = Market.objects.filter(**get_published_filter())[:6]
    recent_posts = BlogPost.objects.filter(**get_published_filter())[:3]
    cofounders = Person.objects.filter(is_cofounder=True, **get_published_filter())[:2]

    context = {
        'services': services,
        'markets': markets,
        'recent_posts': recent_posts,
        'cofounders': cofounders,
    }
    return render(request, 'core/home.html', context)


def about(request):
    """About 메인 페이지"""
    page = StaticPage.objects.filter(key='about', **get_published_filter()).first()
    cofounders = Person.objects.filter(is_cofounder=True, **get_published_filter())
    teams = Team.objects.all()

    context = {
        'page': page,
        'cofounders': cofounders,
        'teams': teams,
    }
    return render(request, 'core/about.html', context)


def about_us(request):
    """About Us 페이지"""
    page = StaticPage.objects.filter(key='about-us', **get_published_filter()).first()

    context = {
        'page': page,
    }
    return render(request, 'core/about_us.html', context)


def co_founders(request):
    """Co-Founders 페이지"""
    cofounders = Person.objects.filter(is_cofounder=True, **get_published_filter())

    context = {
        'cofounders': cofounders,
    }
    return render(request, 'core/co_founders.html', context)


def teams(request):
    """Teams 페이지"""
    teams_list = Team.objects.prefetch_related('people').all()

    context = {
        'teams': teams_list,
    }
    return render(request, 'core/teams.html', context)


def services(request):
    """Services 목록 페이지"""
    services_list = Service.objects.filter(**get_published_filter())

    context = {
        'services': services_list,
    }
    return render(request, 'core/services.html', context)


def service_detail(request, slug):
    """서비스 상세 페이지"""
    service = get_object_or_404(Service, slug=slug, **get_published_filter())
    related_posts = service.blog_posts.filter(**get_published_filter())[:3]

    context = {
        'service': service,
        'related_posts': related_posts,
    }
    return render(request, 'core/service_detail.html', context)


def markets(request):
    """Markets 목록 페이지"""
    markets_list = Market.objects.filter(**get_published_filter())

    context = {
        'markets': markets_list,
    }
    return render(request, 'core/markets.html', context)


def market_detail(request, slug):
    """마켓 상세 페이지"""
    market = get_object_or_404(Market, slug=slug, **get_published_filter())
    related_services = market.services.filter(**get_published_filter())
    related_posts = market.blog_posts.filter(**get_published_filter())[:3]

    context = {
        'market': market,
        'related_services': related_services,
        'related_posts': related_posts,
    }
    return render(request, 'core/market_detail.html', context)


def blog(request):
    """블로그 메인 페이지"""
    categories = BlogCategory.objects.filter(**get_published_filter())
    posts_list = BlogPost.objects.filter(**get_published_filter())

    paginator = Paginator(posts_list, 9)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    context = {
        'categories': categories,
        'posts': posts,
    }
    return render(request, 'core/blog.html', context)


def blog_category(request, category_slug):
    """블로그 카테고리 페이지"""
    category = get_object_or_404(BlogCategory, slug=category_slug, **get_published_filter())
    posts_list = BlogPost.objects.filter(category=category, **get_published_filter())

    paginator = Paginator(posts_list, 9)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, 'core/blog_category.html', context)


def blog_post(request, category_slug, post_slug):
    """블로그 포스트 상세 페이지"""
    post = get_object_or_404(
        BlogPost,
        slug=post_slug,
        category__slug=category_slug,
        **get_published_filter()
    )
    related_posts = BlogPost.objects.filter(
        category=post.category,
        **get_published_filter()
    ).exclude(pk=post.pk)[:3]

    context = {
        'post': post,
        'related_posts': related_posts,
    }
    return render(request, 'core/blog_post.html', context)


def tags(request):
    """태그 목록 페이지"""
    tags_list = Tag.objects.all()

    context = {
        'tags': tags_list,
    }
    return render(request, 'core/tags.html', context)


def tag_detail(request, slug):
    """태그별 포스트 목록"""
    tag = get_object_or_404(Tag, slug=slug)
    posts_list = tag.posts.filter(**get_published_filter())

    paginator = Paginator(posts_list, 9)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    context = {
        'tag': tag,
        'posts': posts,
    }
    return render(request, 'core/tag_detail.html', context)


def contact_us(request):
    """Contact Us 페이지"""
    page = StaticPage.objects.filter(key='contact-us', **get_published_filter()).first()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message. We will get back to you soon!')
            return redirect('core:contact_us')
    else:
        form = ContactForm()

    context = {
        'page': page,
        'form': form,
    }
    return render(request, 'core/contact_us.html', context)


def terms_of_use(request):
    """Terms of Use 페이지"""
    page = StaticPage.objects.filter(key='terms-of-use', **get_published_filter()).first()

    context = {
        'page': page,
    }
    return render(request, 'core/terms_of_use.html', context)
