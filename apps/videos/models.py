import re

from django.db import models
from django.core.exceptions import ValidationError


class Video(models.Model):

    VIDEO_TYPE_CHOICES = [
        ('upload', 'Uploaded Video'),
        ('external', 'External Video Link'),
    ]

    title = models.CharField(max_length=150)

    description = models.TextField(blank=True)

    video_type = models.CharField(
        max_length=20,
        choices=VIDEO_TYPE_CHOICES,
        default='upload'
    )

    video_file = models.FileField(
        upload_to='videos/',
        blank=True,
        null=True
    )

    video_url = models.URLField(
        blank=True,
        null=True
    )

    thumbnail = models.ImageField(
        upload_to='video_thumbnails/',
        blank=True,
        null=True
    )

    is_featured = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()

        if self.video_type == 'upload':
            if not self.video_file:
                raise ValidationError({
                    'video_file': 'Upload a video file for this type.'
                })

        elif self.video_type == 'external':
            if not self.video_url:
                raise ValidationError({
                    'video_url': 'Paste a video link for this type.'
                })

    @property
    def youtube_id(self):
        """Return the YouTube video ID from a supported link, or ''."""
        match = re.search(
            r'(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([\w-]{11})',
            self.video_url or ''
        )
        return match.group(1) if match else ''

    @property
    def vimeo_id(self):
        """Return the Vimeo video ID from a supported link, or ''."""
        match = re.search(
            r'vimeo\.com/(?:video/)?(\d+)',
            self.video_url or ''
        )
        return match.group(1) if match else ''

    @property
    def preview_image(self):
        """Card image: your thumbnail, else the YouTube thumbnail."""
        if self.thumbnail:
            return self.thumbnail.url
        if self.youtube_id:
            return f'https://img.youtube.com/vi/{self.youtube_id}/hqdefault.jpg'
        return ''

    @property
    def source_url(self):
        """What the popup plays when a card is clicked."""
        if self.video_type == 'upload':
            return self.video_file.url if self.video_file else ''

        if self.youtube_id:
            return (
                f'https://www.youtube.com/embed/{self.youtube_id}'
                f'?autoplay=1&rel=0&playsinline=1'
            )

        if self.vimeo_id:
            return f'https://player.vimeo.com/video/{self.vimeo_id}?autoplay=1'

    @property
    def card_embed_url(self):
        """Muted, looping, controls-free embed used inside the cards."""
        if self.youtube_id:
            vid = self.youtube_id
            return (
                f'https://www.youtube.com/embed/{vid}'
                f'?autoplay=1&mute=1&loop=1&playlist={vid}'
                f'&controls=0&playsinline=1&rel=0&modestbranding=1'
            )
        if self.vimeo_id:
            return (
                f'https://player.vimeo.com/video/{self.vimeo_id}'
                f'?autoplay=1&muted=1&loop=1&background=1'
            )


        return ''