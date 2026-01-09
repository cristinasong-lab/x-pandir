from django.db import models
from django.utils.text import slugify


class SeoFields(models.Model):
    """SEO 관련 필드를 제공하는 추상 모델"""
    meta_title = models.CharField(max_length=70, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)
    og_title = models.CharField(max_length=95, blank=True)
    og_description = models.CharField(max_length=200, blank=True)
    og_image = models.ImageField(upload_to="og/", blank=True, null=True)
    canonical_url = models.URLField(blank=True)

    class Meta:
        abstract = True


class PublishFields(models.Model):
    """발행 상태 관련 필드를 제공하는 추상 모델"""
    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_ARCHIVED = "archived"
    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
        (STATUS_ARCHIVED, "Archived"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    published_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        abstract = True


class StaticPage(SeoFields, PublishFields):
    """
    /about, /about/us 같은 '고정 페이지'를 담당.
    /contact-us, /terms-of-use 도 여기로 관리.
    """
    key = models.CharField(
        max_length=50,
        unique=True,
        help_text="예: about, about-us, contact-us, terms-of-use"
    )
    slug = models.SlugField(max_length=120, unique=True)
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="children"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.key)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Team(models.Model):
    """
    /about/teams
    """
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Person(SeoFields, PublishFields):
    """
    /about/co-founders 및 팀 멤버 공통 인물 모델.
    """
    first_name = models.CharField(max_length=60)
    last_name = models.CharField(max_length=60, blank=True)
    display_name = models.CharField(max_length=120, help_text="사이트에 노출될 이름")
    title = models.CharField(max_length=160, blank=True, help_text="예: Co-Founder & SEO Lead")
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to="people/", blank=True, null=True)

    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)

    is_cofounder = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    teams = models.ManyToManyField(
        Team,
        through="TeamMembership",
        related_name="people",
        blank=True
    )

    class Meta:
        ordering = ['order']
        verbose_name_plural = "People"

    def __str__(self):
        return self.display_name


class TeamMembership(models.Model):
    """
    Person - Team 다대다 중간테이블 (역할/정렬/기간 등 확장 가능)
    """
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    role_in_team = models.CharField(
        max_length=120,
        blank=True,
        help_text="예: SEO Strategist, Copywriter"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = [("person", "team")]
        ordering = ['order']

    def __str__(self):
        return f"{self.person} @ {self.team}"


class Market(SeoFields, PublishFields):
    """
    /markets/south-korea 등
    """
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to="markets/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Service(SeoFields, PublishFields):
    """
    /services/seo 등
    """
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    icon = models.ImageField(upload_to="services/icons/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    markets = models.ManyToManyField(
        Market,
        related_name="services",
        blank=True,
        help_text="이 서비스가 제공되는 마켓들"
    )

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class BlogCategory(SeoFields, PublishFields):
    """
    /blog/insights, /blog/case-studies 같은 섹션
    """
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Blog Categories"

    def __str__(self):
        return self.name


class BlogPost(SeoFields, PublishFields):
    """
    /blog/{category}/{post-slug} 형태를 권장.
    """
    category = models.ForeignKey(
        BlogCategory,
        on_delete=models.PROTECT,
        related_name="posts"
    )
    slug = models.SlugField(max_length=180, unique=True)
    title = models.CharField(max_length=220)
    excerpt = models.TextField(blank=True)
    content = models.TextField()

    cover_image = models.ImageField(upload_to="blog/", blank=True, null=True)

    authors = models.ManyToManyField(
        Person,
        related_name="blog_posts",
        blank=True
    )
    related_services = models.ManyToManyField(
        Service,
        related_name="blog_posts",
        blank=True
    )
    related_markets = models.ManyToManyField(
        Market,
        related_name="blog_posts",
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title


class ContactSubmission(models.Model):
    """
    /contact-us 페이지의 문의 폼 데이터 저장
    """
    name = models.CharField(max_length=120)
    email = models.EmailField()
    company = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.email} ({self.created_at.strftime('%Y-%m-%d')})"


class Tag(models.Model):
    """
    블로그 포스트에 사용할 태그
    """
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=60, unique=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# BlogPost에 태그 연결을 위한 ManyToMany 추가
BlogPost.add_to_class(
    'tags',
    models.ManyToManyField(Tag, related_name='posts', blank=True)
)
