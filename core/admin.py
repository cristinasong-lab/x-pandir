from django.contrib import admin
from .models import (
    StaticPage, Team, Person, TeamMembership,
    Market, Service, BlogCategory, BlogPost,
    ContactSubmission, Tag
)


class SeoFieldsAdminMixin:
    """SEO 필드를 위한 Admin Mixin"""
    fieldsets_seo = (
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


class PublishFieldsAdminMixin:
    """발행 상태 필드를 위한 Admin Mixin"""
    fieldsets_publish = (
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
    )


@admin.register(StaticPage)
class StaticPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'key', 'slug', 'parent', 'status', 'order']
    list_filter = ['status', 'parent']
    search_fields = ['title', 'key', 'content']
    prepopulated_fields = {'slug': ('key',)}
    ordering = ['order']
    fieldsets = (
        (None, {
            'fields': ('key', 'slug', 'title', 'content', 'parent', 'order'),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']


class TeamMembershipInline(admin.TabularInline):
    model = TeamMembership
    extra = 1


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['display_name', 'title', 'is_cofounder', 'status', 'order']
    list_filter = ['is_cofounder', 'status', 'teams']
    search_fields = ['first_name', 'last_name', 'display_name', 'bio']
    ordering = ['order']
    inlines = [TeamMembershipInline]
    fieldsets = (
        (None, {
            'fields': (
                ('first_name', 'last_name'),
                'display_name', 'title', 'bio', 'photo'
            ),
        }),
        ('Contact', {
            'fields': ('email', 'linkedin_url', 'website_url'),
        }),
        ('Settings', {
            'fields': ('is_cofounder', 'order'),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(TeamMembership)
class TeamMembershipAdmin(admin.ModelAdmin):
    list_display = ['person', 'team', 'role_in_team', 'order']
    list_filter = ['team']
    search_fields = ['person__display_name', 'team__name', 'role_in_team']
    ordering = ['team', 'order']


@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'status', 'order']
    list_filter = ['status']
    search_fields = ['name', 'summary', 'content']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'summary', 'content', 'hero_image', 'order'),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'status', 'order']
    list_filter = ['status', 'markets']
    search_fields = ['name', 'summary', 'content']
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ['markets']
    ordering = ['order']
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'summary', 'content', 'icon', 'order'),
        }),
        ('Markets', {
            'fields': ('markets',),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'status', 'order']
    list_filter = ['status']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'description', 'order'),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'status', 'published_at', 'created_at']
    list_filter = ['status', 'category', 'authors', 'tags']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['authors', 'tags', 'related_services', 'related_markets']
    date_hierarchy = 'created_at'
    fieldsets = (
        (None, {
            'fields': ('category', 'slug', 'title', 'excerpt', 'content', 'cover_image'),
        }),
        ('Relations', {
            'fields': ('authors', 'tags', 'related_services', 'related_markets'),
        }),
        ('Publishing', {
            'fields': ('status', 'published_at'),
        }),
        ('SEO Settings', {
            'classes': ('collapse',),
            'fields': (
                'meta_title', 'meta_description',
                'og_title', 'og_description', 'og_image',
                'canonical_url'
            ),
        }),
    )


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'company', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'company', 'message']
    date_hierarchy = 'created_at'
    readonly_fields = ['name', 'email', 'company', 'phone', 'message', 'created_at']

    def has_add_permission(self, request):
        return False


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
