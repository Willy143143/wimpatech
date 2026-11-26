
from django.db import models


class Project(models.Model):

    CATEGORY_CHOICES = [
        ('youtube', 'YouTube Thumbnails'),
        ('social', 'Social Media Designs'),
        ('branding', 'Brand Identity'),
        ('posters', 'Posters & Banners'),
        ('advertising', 'Advertising Graphics'),
        ('other', 'Other Designs'),
    ]

    title = models.CharField(max_length=150)

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default='other'
    )

    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='portfolio/'
    )

    is_featured = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
